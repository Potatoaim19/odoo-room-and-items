# -*- coding: utf-8 -*-
# from odoo import http


# class BaoTriTaiSan(http.Controller):
#     @http.route('/bao_tri_tai_san/bao_tri_tai_san', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/bao_tri_tai_san/bao_tri_tai_san/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('bao_tri_tai_san.listing', {
#             'root': '/bao_tri_tai_san/bao_tri_tai_san',
#             'objects': http.request.env['bao_tri_tai_san.bao_tri_tai_san'].search([]),
#         })

#     @http.route('/bao_tri_tai_san/bao_tri_tai_san/objects/<model("bao_tri_tai_san.bao_tri_tai_san"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('bao_tri_tai_san.object', {
#             'object': obj
#         })
