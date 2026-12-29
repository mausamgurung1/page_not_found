{
    'name': 'Page 404 Page',
    'version': '18.0.1.1.0',
    'category': 'Website',
    'summary': 'Animated "page not found" screen',
    'depends': ['web', 'http_routing'],
    'data': ['views/error_404_templates.xml'],
    'author':'Mausam Gurung',
    'assets': {
        'web.assets_frontend': ['page_not_found/static/src/scss/error_404.scss'],
        'web.assets_backend': [
            'page_not_found/static/src/scss/error_404.scss',
            'page_not_found/static/src/backend/*',
        ],
    },
    'installable': True,
    'license': 'LGPL-3',
}
