# -*- coding: utf-8 -*-
{
    'name': 'Quản lý văn bản',
    'version': '1.0',
    'summary': 'Quản lý văn bản đến/đi',
    'category': 'Administration',
    'author': 'You',
    'depends': ['base', 'nhan_su'],
    'data': [
        'security/ir.model.access.csv',
        'views/van_ban_den.xml',
        'views/menu.xml',
        'views/nhan_vien_inherit_view.xml',
    ],
    'installable': True,
    'application': True,
}
