from odoo import models, fields

class VanBanDen(models.Model):
    _name = 'van_ban_den'
    _description = 'Văn bản đến'

    name = fields.Char(string="Số hiệu", required=True)
    tieu_de = fields.Char(string="Tiêu đề")

    nhan_vien_xu_ly_id = fields.Many2one(
        "nhan_vien",
        string="Nhân viên xử lý",
        required=True
    )

    nhan_vien_ky_id = fields.Many2one(
        "nhan_vien",
        string="Người ký"
    )

    ngay_den = fields.Date(string="Ngày đến")
    ghi_chu = fields.Text(string="Ghi chú")
