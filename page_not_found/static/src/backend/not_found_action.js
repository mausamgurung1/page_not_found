/** @odoo-module **/

import { Component } from "@odoo/owl";
import { browser } from "@web/core/browser/browser";
import { registry } from "@web/core/registry";

export class NotFoundAction extends Component {
    static template = "custom_404.NotFoundAction";
    static props = ["*"];

    goBack() {
        browser.history.back();
    }
}

registry.category("actions").add("custom_404", NotFoundAction);
