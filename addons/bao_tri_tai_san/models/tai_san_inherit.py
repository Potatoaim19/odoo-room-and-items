from odoo import models, fields

class TaiSan(models.Model):
    _inherit = 'tai_san'

    bao_tri_ids = fields.One2many(
        'bao_tri_tai_san',
        'tai_san_id',
        string='Lịch sử bảo trì'
    )

    ngay_bao_tri_gan_nhat = fields.Date(
        string='Ngày bảo trì gần nhất',
        compute='_compute_ngay_bao_tri_gan_nhat',
        store=True
    )

    def _compute_ngay_bao_tri_gan_nhat(self):
        for rec in self:
            if rec.bao_tri_ids:
                rec.ngay_bao_tri_gan_nhat = max(rec.bao_tri_ids.mapped('ngay_bao_tri'))
            else:
                rec.ngay_bao_tri_gan_nhat = False
