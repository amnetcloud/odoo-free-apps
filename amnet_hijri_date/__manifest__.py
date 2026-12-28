{
    'name': 'Hijri Date (Umm al-Qura)',
    'version': '18.0.1.0.2',
    'summary': 'Show the Umm al-Qura Hijri date next to every date in Odoo and print it on reports',
    'author': 'AMnet',
    'website': 'https://odoo.amnet.cloud',
    'category': 'Productivity',
    'license': 'LGPL-3',
    'depends': ['web'],
    'assets': {
        'web.assets_backend': [
            'amnet_hijri_date/static/src/hijri.js',
            'amnet_hijri_date/static/src/hijri.xml',
            'amnet_hijri_date/static/src/hijri.scss',
        ],
    },
    'images': ['static/description/banner.gif', 'static/description/main_screenshot.jpg'],
    'installable': True,
    'application': False,
}
