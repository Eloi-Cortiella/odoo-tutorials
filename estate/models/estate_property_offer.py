from odoo import fields, models

class EstatePropertyOffer(models.Model):
 _name = "estate.property.offer"
 _description = "Model per estate.property.offer"
 price = fields.Float('Preu')
 property_id = fields.Many2one('estate.property', string='Propietat',required=True)