# -*- coding: utf-8 -*-
from odoo import models, fields, api
from odoo.exceptions import ValidationError
from datetime import datetime, timedelta

class LichDatPhong(models.Model):
    _name = 'lich_dat_phong'
    _description = 'Lịch đặt phòng'

    name = fields.Char("Tiêu đề cuộc họp", required=True)
    phong_hop_id = fields.Many2one('phong_hop', string="Phòng họp", required=True)
    nguoi_dat_id = fields.Many2one('nhan_vien', string="Người đặt", required=True)

    thoi_gian_bat_dau = fields.Datetime("Bắt đầu", default=fields.Datetime.now, required=True)
    thoi_gian_ket_thuc = fields.Datetime("Kết thúc (Hẹn trả)", required=True)
    ngay_tra_thuc_te = fields.Datetime("Ngày báo cáo trả phòng")

    tinh_trang = fields.Selection([
        ('dang_dung', 'Đang sử dụng'),
        ('cho_duyet', 'Đã báo cáo - Chờ duyệt'),
        ('hoan_tat', 'Đã hoàn tất'),
    ], string="Trạng thái", default='dang_dung')

    # Báo cáo hư hại phòng
    muc_do_hu_hai_phong = fields.Selection([
        ('0', 'Sạch sẽ/Bình thường'),
        ('1', 'Hơi bẩn/Hư nhẹ'),
        ('2', 'Hư hỏng trang thiết bị'),
    ], string="Tình trạng phòng khi trả")
    ghi_chu_hu_hai = fields.Text("Chi tiết hư hại phòng")

    @api.constrains('phong_hop_id', 'thoi_gian_bat_dau', 'thoi_gian_ket_thuc')
    def _check_trung_lich(self):
        """Logic kiểm tra phòng trống: Không cho phép trùng lịch họp"""
        for rec in self:
            overlap = self.search([
                ('id', '!=', rec.id),
                ('phong_hop_id', '=', rec.phong_hop_id.id),
                ('tinh_trang', '!=', 'hoan_tat'),
                ('thoi_gian_bat_dau', '<', rec.thoi_gian_ket_thuc),
                ('thoi_gian_ket_thuc', '>', rec.thoi_gian_bat_dau),
            ])
            if overlap:
                raise ValidationError("Phòng họp này đã có người đặt trong thời gian bạn chọn! Vui lòng kiểm tra lại phòng trống.")

    # Các hàm action_bao_cao_tra_phong và action_xac_nhan_tra_phong giữ nguyên
    def action_bao_cao_tra_phong(self):
        for rec in self:
            if not rec.ghi_chu_hu_hai:
                raise ValidationError("Bạn phải miêu tả rõ tình trạng phòng trong mục Chi tiết hư hại phòng!")
            now = datetime.now()
            if now < rec.thoi_gian_ket_thuc:
                rec.nguoi_dat_id.action_cong_tick_phat()
                raise ValidationError("Chưa hết giờ họp! Bạn không thể trả phòng sớm. Bạn đã bị 1 tick phạt.")
            if now > (rec.thoi_gian_ket_thuc + timedelta(days=3)):
                rec.nguoi_dat_id.action_cong_tick_phat()
            rec.write({'tinh_trang': 'cho_duyet', 'ngay_tra_thuc_te': now})

    def action_xac_nhan_tra_phong(self):
        for rec in self: rec.write({'tinh_trang': 'hoan_tat'})

class NhanVienInherit(models.Model):
    _inherit = 'nhan_vien'
    def action_dat_phong_nhanh(self):
        return {
            'name': 'Đặt phòng họp nhanh',
            'type': 'ir.actions.act_window',
            'res_model': 'lich_dat_phong',
            'view_mode': 'form',
            'target': 'new',
            'context': {'default_nguoi_dat_id': self.id},
        }
