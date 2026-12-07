# -*- coding: utf-8 -*-
def migrate(cr, version):
    cr.execute("""
        UPDATE product_product pp
        SET substatus = pt.substatus
        FROM product_template pt
        WHERE pp.product_tmpl_id = pt.id
          AND pp.substatus IS NULL
          AND pt.substatus IS NOT NULL
    """)
    cr.execute("""
        UPDATE product_product pp
        SET status = pt.status
        FROM product_template pt
        WHERE pp.product_tmpl_id = pt.id
          AND pp.status IS NULL
          AND pt.status IS NOT NULL
    """)
