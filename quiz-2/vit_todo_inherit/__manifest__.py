#-*- coding: utf-8 -*-

{
    "name": "OWL To-do-List Inherited",
    "version": "18.0.1.0.0",
    "depends": [
        "base",
        "vit_todo",
        "web"
    ],
    "author": "Akhmad Daniel Sembiring",
    "category": "Utility",
    "website": "http://vitraining.com",
    "images": [
        "static/description/images/main_screenshot.jpg"
    ],
    "price": "100",
    "license": "OPL-1",
    "currency": "USD",
    "summary": "",
    "description": "",
    "data": [
        "view/todo.xml"
    ],
    "installable": True,
    "auto_install": False,
    "application": True,
    "assets": {
        "web.assets_backend": [
            "vit_todo_inherit/static/src/js/components/todo_list.js",
            "vit_todo_inherit/static/src/js/components/todo_list.xml",
            'web/static/lib/bootstrap/js/bootstrap.bundle.js'
        ]
    }
}
