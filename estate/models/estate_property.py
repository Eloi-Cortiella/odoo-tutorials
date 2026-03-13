from odoo import fields, models
from dateutil.relativedelta import relativedelta

class EstateProperty(models.Model):
 _name = 'estate.property'
 _description = 'Model per estate_property'
 name = fields.Char('Propietat Immobiliària', required=True)
 description = fields.Text('Descripció')
 date_availability = fields.Date("Data de disponibilitat", default=fields.Date.today()+relativedelta(months=3), copy=False)
 selling_price = fields.Float('Preu de venda', required=True, default=0.0)
 postalcode = fields.Char('Codi postal')
 bedrooms = fields.Integer('Habitacions', readonly=False, default=2)
 state = fields.Selection([
     ('nou', 'Nou'),
     ('oferta_rebuda', 'Oferta Rebuda'),
     ('oferta_acceptada', 'Oferta Acceptada'),
     ('venut', 'Venut'),
     ('cancel·lat', 'Cancel·lat')
 ], required=True, copy=False, default='nou')
 active = fields.Boolean('Actiu', default=True)