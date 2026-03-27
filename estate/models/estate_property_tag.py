from odoo import fields, models

class EstatePropertyTag(models.Model):
 _name = "estate.property.tag"
 _description = "Etiqueta per a les propietats immobiliàries"
 name = fields.Char(string="Nom", required=True)
 color = fields.Integer(string="Color")