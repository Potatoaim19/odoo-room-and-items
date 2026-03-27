from odoo import models, fields

class NhanVien(models.Model):
    _inherit = 'nhan_vien'

    van_ban_den_count = fields.Integer(
        string="Số văn bản đến",
        compute='_compute_vb_count'
    )
    van_ban_den_ids = fields.One2many(
        'van_ban_den',
        'nhan_vien_xu_ly_id',
        string="Văn bản đến"
    )

    def _compute_vb_count(self):
        for rec in self:
            rec.van_ban_den_count = self.env['van_ban_den'].search_count([
                ('nhan_vien_xu_ly_id', '=', rec.id)
            ])
