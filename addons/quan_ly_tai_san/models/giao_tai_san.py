# -*- coding: utf-8 -*-
from odoo import models, fields, api
from odoo.exceptions import ValidationError
from datetime import datetime, timedelta

class PhieuMuonTaiSan(models.Model):
    _name = 'phieu_muon_tai_san'
    _description = 'Phiếu mượn tài sản tập trung'

    name = fields.Char("Mã phiếu", default="Mới", readonly=True)
    nhan_vien_id = fields.Many2one('nhan_vien', string="Nhân viên mượn", required=True)
    phong_hop_id = fields.Many2one('phong_hop', string="Sử dụng tại phòng")
    ngay_muon = fields.Datetime("Ngày mượn", default=fields.Datetime.now)
    thoi_gian_tra_du_kien = fields.Datetime("Hẹn trả tất cả", required=True)
    line_ids = fields.One2many('giao_tai_san', 'phieu_muon_id', string="Danh sách đồ đạc")

    @api.model
    def create(self, vals):
        if vals.get('name', 'Mới') == 'Mới':
            vals['name'] = 'PM' + datetime.now().strftime('%Y%m%d%H%M%S')
        return super(PhieuMuonTaiSan, self).create(vals)

class GiaoTaiSan(models.Model):
    _name = 'giao_tai_san'
    _description = 'Lịch sử giao tài sản'
    _order = 'ngay_tra_thuc_te desc, ngay_giao desc'

    phieu_muon_id = fields.Many2one('phieu_muon_tai_san', string="Phiếu mượn", ondelete='cascade')
    tai_san_id = fields.Many2one('tai_san', string="Tài sản", required=True)
    nhan_vien_id = fields.Many2one('nhan_vien', string="Nhân viên", related='phieu_muon_id.nhan_vien_id', store=True)
    phong_hop_id = fields.Many2one('phong_hop', string="Phòng", related='phieu_muon_id.phong_hop_id', store=True)

    ngay_giao = fields.Datetime(string="Ngày giao", related='phieu_muon_id.ngay_muon', store=True)
    thoi_gian_tra_du_kien = fields.Datetime(string="Hẹn trả", related='phieu_muon_id.thoi_gian_tra_du_kien', store=True)
    ngay_tra_thuc_te = fields.Datetime(string="Ngày báo cáo trả")

    tinh_trang = fields.Selection([
        ('dang_giao', 'Đang sử dụng'),
        ('cho_duyet', 'Đã báo cáo - Chờ duyệt'),
        ('da_tra', 'Đã hoàn tất'),
    ], string="Trạng thái", default='dang_giao')

    muc_do_ton_hao = fields.Selection([
        ('0', 'Tốt/Bình thường'),
        ('1', 'Hư hỏng nhẹ'),
        ('2', 'Hư hỏng nặng'),
        ('3', 'Mất/Không thể phục hồi'),
    ], string="Mức độ hư hại")
    chi_tiet_hu_hai = fields.Text("Chi tiết tình trạng (Bắt buộc)")

    @api.model
    def create(self, vals):
        rec = super().create(vals)
        if rec.tai_san_id:
            rec.tai_san_id.write({'nhan_vien_phu_trach_id': rec.nhan_vien_id.id, 'tinh_trang': 'dang_su_dung'})
        return rec

    def action_bao_cao_tra_do(self):
        """Mô hình Tự động Đánh giá và Đánh Tick"""
        for rec in self:
            if not rec.chi_tiet_hu_hai:
                raise ValidationError("Bạn phải miêu tả rõ tình trạng đồ đạc!")

            now = datetime.now()
            tong_tick_phat = 0

            # 1. Phạt thời gian (+1 tick)
            if now < rec.thoi_gian_tra_du_kien: tong_tick_phat += 1
            elif now > (rec.thoi_gian_tra_du_kien + timedelta(days=3)): tong_tick_phat += 1

            # 2. Phạt hư hại (Theo mức độ)
            if rec.muc_do_ton_hao == '1': tong_tick_phat += 1
            elif rec.muc_do_ton_hao == '2': tong_tick_phat += 2
            elif rec.muc_do_ton_hao == '3': tong_tick_phat += 3

            if tong_tick_phat > 0:
                rec.nhan_vien_id.action_cong_tick_phat(ticks=tong_tick_phat)

            rec.write({'tinh_trang': 'cho_duyet', 'ngay_tra_thuc_te': now})

    def action_xac_nhan_hoan_tat(self):
        for rec in self:
            rec.write({'tinh_trang': 'da_tra'})
            rec.tai_san_id.write({'nhan_vien_phu_trach_id': False, 'tinh_trang': 'tot'})

    def action_mo_popup_tra_nhanh(self):
        return {
            'name': 'Báo cáo trả tài sản',
            'type': 'ir.actions.act_window',
            'res_model': 'giao_tai_san',
            'view_mode': 'form',
            'res_id': self.id,
            'view_id': self.env.ref('quan_ly_tai_san.view_giao_tai_san_form_tra_nhanh').id,
            'target': 'new',
        }

class NhanVienInherit(models.Model):
    _inherit = 'nhan_vien'

    giao_tai_san_ids = fields.One2many('giao_tai_san', 'nhan_vien_id', string="Lịch sử tài sản")
    tai_san_count = fields.Integer(string="Số lượng tài sản", compute='_compute_tai_san_count')

    def _compute_tai_san_count(self):
        for rec in self:
            rec.tai_san_count = self.env['giao_tai_san'].search_count([
                ('nhan_vien_id', '=', rec.id),
                ('tinh_trang', '=', 'dang_giao')
            ])

    def action_open_tai_san_list(self):
        return {
            'name': 'Tài sản đang mượn',
            'type': 'ir.actions.act_window',
            'res_model': 'giao_tai_san',
            'view_mode': 'tree,form',
            'domain': [('nhan_vien_id', '=', self.id), ('tinh_trang', '=', 'dang_giao')],
            'context': {'default_nhan_vien_id': self.id},
        }

    def action_muon_tai_san_nhanh(self):
        return {
            'name': 'Lập phiếu mượn đồ',
            'type': 'ir.actions.act_window',
            'res_model': 'phieu_muon_tai_san',
            'view_mode': 'form',
            'target': 'new',
            'context': {'default_nhan_vien_id': self.id},
        }
