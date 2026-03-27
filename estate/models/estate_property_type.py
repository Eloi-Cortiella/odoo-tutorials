from odoo import models, fields

class EstatePropertyType(models.Model):
    _name = "estate.property.type"
    _description = "Tipus de propietat"
    _order = "name"

    name = fields.Char(string="Nom", required=True)