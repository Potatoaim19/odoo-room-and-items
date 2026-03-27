{
    'name': 'Quản lý phòng họp',
    'version': '1.0',
    'category': 'Operations',
    'depends': ['nhan_su'],
    'data': [
        'security/ir.model.access.csv',
        'views/phong_hop_view.xml',
        'views/lich_dat_phong_view.xml',
        'views/nhan_vien_inherit_view.xml',
        'demo/phong_hop_demo.xml', # Chuyển lên đây
    ],
    'application': True,
}
