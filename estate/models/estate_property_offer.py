from odoo import fields, models
from odoo.exceptions import UserError

class EstatePropertyOffer(models.Model):
 _name = "estate.property.offer"
 _description = "Model per estate.property.offer"
 price = fields.Float(string='Preu ofert', required=True)
 state = fields.Selection([
    ('acceptat', 'Acceptat'),
    ('rebutjat', 'Rebutjat'),
    ('en_proces', 'En procés')
 ], string='Estat', default='en_proces')
 comprador = fields.Many2one('res.partner', string='Comprador', required=True)
 comentaris = fields.Text(string='Comentaris')
 property_id = fields.Many2one('estate.property', string='Propietat', required=True)

 def action_accept_offer(self):
    for offer in self:
        offer.property_id.write({
            'comprador': offer.comprador.id,
            'selling_price_final': offer.price,
            'state': 'oferta_acceptada',
        })
        offer.state = 'acceptat'
        # offer.property_id.state = 'oferta_acceptada'
        # Rebutjar altres ofertes
        other_offers = self.search([
            ('property_id', '=', offer.property_id.id),
            ('id', '!=', offer.id)
        ])
        other_offers.write({'state': 'rebutjat'})