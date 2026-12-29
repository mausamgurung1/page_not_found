{
    'name': '404 Page Not Found',
    'version': '19.0.1.0.0',
    'author': 'Mausam',
    'category': 'Website',
    'summary': 'Animated "page not found" screen',
    'depends': ['web', 'http_routing'],
    'data': ['views/error_404_templates.xml'],
    'aurthor ': 'Mausam Gurung',
    'assets': {
        'web.assets_frontend': ['custom_404/static/src/scss/error_404.scss'],
        'web.assets_backend': [
            'custom_404/static/src/scss/error_404.scss',
            'custom_404/static/src/backend/*',
        ],
    },
    'installable': True,
    'license': 'LGPL-3',
}
