# -*- coding: utf-8 -*-

# from odoo import models, fields, api


# class quan_ly_van_ban(models.Model):
#     _name = 'quan_ly_van_ban.quan_ly_van_ban'
#     _description = 'quan_ly_van_ban.quan_ly_van_ban'

#     name = fields.Char()
#     value = fields.Integer()
#     value2 = fields.Float(compute="_value_pc", store=True)
#     description = fields.Text()
#
#     @api.depends('value')
#     def _value_pc(self):
#         for record in self:
#             record.value2 = float(record.value) / 100
