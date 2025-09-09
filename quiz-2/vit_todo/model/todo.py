#!/usr/bin/python
#-*- coding: utf-8 -*-

from odoo import models, fields, api, _
from odoo.exceptions import UserError

class todo(models.Model):

    _name = "vit.todo"
    _description = "vit.todo"


    def action_reload_view(self):
        pass

    name = fields.Char( required=True, copy=False, string=_("Name"))
    description = fields.Text( string=_("Description"))
    color = fields.Char( string=_("Color"))
    is_completed = fields.Boolean( string=_("Is Completed"))
    
    color_with_square = fields.Html(
        compute="_compute_color_with_square", sanitize=False
    )

    def _compute_color_with_square(self):
        for rec in self:
            rec.color_with_square = f"""
                <span style='display:inline-block;width:14px;height:14px;
                             border:1px solid #ccc;border-radius:3px;
                             margin-right:6px;vertical-align:middle;
                             background-color:{rec.color or "#fff"}'></span>
                {rec.color or ""}
            """