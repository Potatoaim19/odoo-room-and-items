from odoo import models, fields

class BaoTriTaiSan(models.Model):
    _name = 'bao_tri_tai_san'
    _description = 'Bảo trì tài sản'
    _order = 'ngay_bao_tri desc'

    tai_san_id = fields.Many2one(
        'tai_san',
        string='Tài sản',
        required=True,
        ondelete='cascade'
    )

    ngay_bao_tri = fields.Date(
        string='Ngày bảo trì',
        required=True,
        default=fields.Date.today
    )

    loai_bao_tri = fields.Selection(
        [
            ('dinh_ky', 'Định kỳ'),
            ('sua_chua', 'Sửa chữa'),
            ('nang_cap', 'Nâng cấp'),
        ],
        string='Loại bảo trì',
        required=True
    )

    chi_phi = fields.Float(string='Chi phí')

    don_vi_thuc_hien = fields.Char(string='Đơn vị thực hiện')

    ghi_chu = fields.Text(string='Ghi chú')
