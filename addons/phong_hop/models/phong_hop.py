# -*- coding: utf-8 -*-
from odoo import models, fields, api

class PhongHop(models.Model):
    _name = 'phong_hop'
    _description = 'Phòng họp'

    name = fields.Char("Tên phòng", required=True)
    suc_chua = fields.Integer("Sức chứa")
    vi_tri = fields.Char("Vị trí")
    mo_ta = fields.Text("Mô tả")
    active = fields.Boolean(default=True, string="Đang hoạt động")
