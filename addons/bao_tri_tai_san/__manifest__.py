{
    'name': 'Bảo trì tài sản',
    'version': '1.0',
    'summary': 'Quản lý lịch sử bảo trì tài sản',
    'depends': ['quan_ly_tai_san'],
    'data': [
        'security/ir.model.access.csv',
        'views/bao_tri_views.xml',
    ],
    'installable': True,
    'application': False,
}
