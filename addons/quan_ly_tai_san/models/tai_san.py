from odoo import models, fields

class TaiSan(models.Model):
    _name = 'tai_san'
    _description = 'Tài sản'

    name = fields.Char(string="Tên tài sản", required=True)
    ma_tai_san = fields.Char(string="Mã tài sản", required=True)

    # Cập nhật phân loại chi tiết theo yêu cầu
    loai = fields.Selection([
        ('may_chieu', 'Máy chiếu'),
        ('may_tinh', 'Máy tính/Laptop'),
        ('ban_ghe', 'Bàn ghế'),
        ('tai_lieu', 'Tài liệu'),
        ('thiet_bi_khac', 'Thiết bị khác'),
    ], string="Loại tài sản", default='may_tinh')

    # Theo dõi vị trí (phòng họp nào)
    phong_hop_id = fields.Many2one('phong_hop', string="Vị trí (Phòng họp)")

    nhan_vien_phu_trach_id = fields.Many2one('nhan_vien', string="Người quản lý hiện tại")

    tinh_trang = fields.Selection([
        ('tot', 'Tốt'),
        ('hong', 'Hỏng'),
        ('bao_tri', 'Đang bảo trì'),
        ('dang_su_dung', 'Đang sử dụng'),
    ], string="Tình trạng", default='tot')

    giao_tai_san_ids = fields.One2many('giao_tai_san', 'tai_san_id', string="Lịch sử sử dụng")
    ghi_chu = fields.Text(string="Ghi chú")
