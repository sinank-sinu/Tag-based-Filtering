# -*- coding: utf-8 -*-


{
    'name': 'Tag Based Filtering',
    'version': '1.0',
    'category': 'Tag Based Filtering',
    'summary': 'Tag Based Filtering Module',
    'depends': ['base','sale','sale_management'],
    'application': True,
    'installable': True,
    'sequence':9,
'data': [
    'views/res_config_settings_view.xml',
    'views/sale_order_view.xml',
    'views/purchase_order_view.xml',
    ]
}