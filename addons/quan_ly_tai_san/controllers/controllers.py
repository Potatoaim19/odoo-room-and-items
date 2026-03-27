# -*- coding: utf-8 -*-
# from odoo import http


# class QuanLiTaiSan(http.Controller):
#     @http.route('/quan_li_tai_san/quan_li_tai_san', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/quan_li_tai_san/quan_li_tai_san/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('quan_li_tai_san.listing', {
#             'root': '/quan_li_tai_san/quan_li_tai_san',
#             'objects': http.request.env['quan_li_tai_san.quan_li_tai_san'].search([]),
#         })

#     @http.route('/quan_li_tai_san/quan_li_tai_san/objects/<model("quan_li_tai_san.quan_li_tai_san"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('quan_li_tai_san.object', {
#             'object': obj
#         })
