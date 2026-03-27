# -*- coding: utf-8 -*-

# from odoo import models, fields, api


# class bao_tri_tai_san(models.Model):
#     _name = 'bao_tri_tai_san.bao_tri_tai_san'
#     _description = 'bao_tri_tai_san.bao_tri_tai_san'

#     name = fields.Char()
#     value = fields.Integer()
#     value2 = fields.Float(compute="_value_pc", store=True)
#     description = fields.Text()
#
#     @api.depends('value')
#     def _value_pc(self):
#         for record in self:
#             record.value2 = float(record.value) / 100
