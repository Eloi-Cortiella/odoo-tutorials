from odoo import fields, models

class EstatePropertyTag(models.Model):
 _name = "estate.property.tag"
 _description = "Model per estate.property.tag"
 name = fields.Selection([
        ('platja', 'Platja'),
        ('muntanya', 'Muntanya'),
        ('ciutat', 'Ciutat'),
        ('rural', 'Rural'),
 ],'Etiqueta', required=True, default='ciutat', copy=False)