from odoo import fields, models, api
from odoo.exceptions import UserError
from dateutil.relativedelta import relativedelta

class EstateProperty(models.Model):
    _name = 'estate.property'
    _description = 'Model per estate_property'
    _rec_name = "nom"
    nom = fields.Char('Nom', required=True)
    description = fields.Text('Descripció')
    postalcode = fields.Char('Codi postal', required=True)
    date_availability = fields.Date("Data de disponibilitat", default=fields.Date.today()+relativedelta(months=1), copy=False)
    selling_price = fields.Float('Preu de venda esperat', required=True, default=0.0)
    selling_price_final = fields.Float('Preu de venda final', copy=False, readonly=True)
    best_offer = fields.Float('Millor oferta', compute='_calcular_millor_oferta')
    state = fields.Selection([
        ('nova', 'Nova'),
        ('oferta_rebuda', 'Oferta Rebuda'),
        ('oferta_acceptada', 'Oferta Acceptada'),
        ('venuda', 'Venuda'),
        ('cancel·lada', 'Cancel·lada')
    ],'Estat', required=True, copy=False, default='nova')
    bedrooms = fields.Integer("Nombre d'habitacions", required=True, readonly=False)
    type_id = fields.Many2one(
        "estate.property.type",
        string="Tipus",
        required=True
    )
    tag_ids = fields.Many2many("estate.property.tag", string="Etiquetes")
    ascensor = fields.Boolean('Ascensor', default=False)
    parking = fields.Boolean('Parking', default=False)
    renovated = fields.Boolean('Renovat', default=False)
    bathrooms = fields.Integer("Banys", required=True, readonly=False)
    area = fields.Float("Superfície")
    avgPrice = fields.Float('Preu per m2',compute='_calcular_preu_per_metre')
    anyConstruccio = fields.Integer("Any de construcció")
    certificatEnergetic = fields.Selection([
        ('a', 'A'),
        ('b', 'B'),
        ('c', 'C'),
        ('d', 'D'),
        ('e', 'E'),
        ('f', 'F'),
        ('g', 'G'),
    ],'Certificat energètic', required=True, copy=False, default='c')
    active = fields.Boolean('Actiu', default=True)
    offer_ids = fields.One2many('estate.property.offer','property_id', string='Ofertes') # les ofertes han de poder definir-se per l’usuari en l’aplicació.
    comprador = fields.Many2one('res.partner', string='Comprador', copy=False, readonly=True) # ha de ser un contacte existent a l’aplicació. Valor calculat, no modificable i no emmagatzemat en base de dades.
    salesperson_id = fields.Many2one('res.users', string='Comercial', default=lambda self: self.env.user.id)

    #  Funcions
    @api.depends('offer_ids.price', 'offer_ids.state')
    def _calcular_millor_oferta(self):
        for record in self:
            record.best_offer = max(
                (o.price for o in record.offer_ids if o.state != 'rebutjat'),
                default=0.0
            )

    @api.depends('selling_price','area')
    def _calcular_preu_per_metre(self):
        for record in self:
            if record.area > 0 :
                record.avgPrice = record.selling_price/record.area
            else:
                record.avgPrice = None 

    def cancellarPropietat(self):
        for record in self:
            if not record.state == 'venuda':
                record.state = 'cancel·lada'
            else:
                raise UserError('No es pot cancel·lar una propietat venuda')
            return True

    