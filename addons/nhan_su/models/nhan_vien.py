# -*- coding: utf-8 -*-
from odoo import models, fields, api

class NhanVien(models.Model):
    _name = 'nhan_vien'
    _description = 'Thông tin nhân viên'
    _rec_name = 'ma_dinh_danh'

    ma_dinh_danh = fields.Char(string="Mã định danh", required=True)
    ngay_sinh = fields.Date(string="Ngày sinh")
    que_quan = fields.Char(string="Quê quán")
    email = fields.Char(string="Email")
    so_dien_thoai = fields.Char(string="Số điện thoại")

    # Quản lý kỷ luật và lương thưởng
    luong_co_ban = fields.Float(string="Quỹ lương thưởng (VNĐ)", default=10000000)
    so_lan_phat = fields.Integer(string="Tổng số Tick phạt", default=0, readonly=True)
    phan_tram_phat = fields.Float(string="Phần trăm trừ (%)", compute="_compute_phat")
    tien_phat_khau_tru = fields.Float(string="Tiền phạt khấu trừ", compute="_compute_phat")

    @api.depends('so_lan_phat', 'luong_co_ban')
    def _compute_phat(self):
        for rec in self:
            rate = rec.so_lan_phat * 2
            rec.phan_tram_phat = min(rate, 40)
            rec.tien_phat_khau_tru = (rec.luong_co_ban * rec.phan_tram_phat) / 100

    def action_cong_tick_phat(self, ticks=1):
        for rec in self:
            rec.so_lan_phat += ticks
