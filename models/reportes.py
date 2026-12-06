from database import conectar


def reportes_hoy_pedidos():
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("""
                   SELECT COALESCE(SUM(total),0) AS total_dia, COUNT(*) cantidad
                   FROM ventas
                   WHERE DATE(fecha_entrega) = CURRENT_DATE AND estado = 'Entregado'
                   """)
    filas = cursor.fetchone()
    conn.close()
    return filas

def productos_vendidos():
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("""
                    SELECT nombre, COALESCE(SUM(vendidos),0) AS vendidos   
                    FROM (SELECT p.nombre, COALESCE(SUM(dv.cantidad),0) AS vendidos
                    FROM detalle_ventas dv
                    JOIN productos p
                    ON dv.producto_id = p.producto_id
                    JOIN ventas v
                    ON dv.venta_id = v.venta_id
                    WHERE DATE(v.fecha_entrega) = CURRENT_DATE AND v.estado = 'Entregado'
                    GROUP BY p.nombre
                    
                    UNION ALL
                    
                    SELECT p.nombre, COALESCE(SUM(dm.cantidad),0) AS vendidos
                    FROM detalle_mensajerias dm
                    JOIN productos p
                    ON dm.producto_id = p.producto_id
                    JOIN mensajerias m
                    ON dm.mensajeria_id = m.mensajeria_id
                    WHERE DATE(m.fecha_envio) = CURRENT_DATE AND m.estado <> 'Cancelado' AND m.estado <> 'Pendiente'
                    GROUP BY p.nombre) t
                    GROUP BY nombre
                    ORDER BY vendidos DESC
                   """)
    filas = cursor.fetchall()
    conn.close()
    return filas   

def ganancias_pedidos():
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("""
                    SELECT COALESCE(SUM((dv.precio_unitario - dv.costo) * dv.cantidad),0)
                    FROM detalle_ventas dv
                    JOIN productos p
                    ON dv.producto_id = p.producto_id
                    JOIN ventas v
                    ON dv.venta_id = v.venta_id
                    WHERE DATE(v.fecha_entrega) = CURRENT_DATE AND v.estado = 'Entregado'
                   """)
    filas = cursor.fetchone()
    conn.close()
    return filas     

def reportes_hoy_mensajerias():
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("""
                   SELECT COALESCE(SUM(total),0) AS total_dia, COUNT(*) cantidad
                   FROM mensajerias
                   WHERE DATE(fecha_envio) = CURRENT_DATE AND estado <> 'Cancelado' AND estado <> 'Pendiente'
                   """)
    filas = cursor.fetchone()
    conn.close()
    return filas

def ganancias_mensajerias():
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("""
                    SELECT COALESCE(SUM((dm.precio_unitario - dm.costo) * dm.cantidad),0)
                    FROM detalle_mensajerias dm
                    JOIN productos p
                    ON dm.producto_id = p.producto_id
                    JOIN mensajerias m
                    ON dm.mensajeria_id = m.mensajeria_id
                    WHERE DATE(m.fecha_envio) = CURRENT_DATE AND m.estado <> 'Cancelado' AND m.estado <> 'Pendiente'
                   """)
    filas = cursor.fetchone()
    conn.close()
    return filas  

def reportes_fecha_pedidos(fecha):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("""
                   SELECT COALESCE(SUM(total),0) AS total_dia, COUNT(*) cantidad
                   FROM ventas
                   WHERE DATE(fecha_entrega) = %s AND estado = 'Entregado'
                   """, (fecha,))
    filas = cursor.fetchone()
    conn.close()
    return filas

def productos_fecha_vendidos(fecha):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("""
                    SELECT nombre, COALESCE(SUM(vendidos),0) AS vendidos   
                    FROM (SELECT p.nombre, COALESCE(SUM(dv.cantidad),0) AS vendidos
                    FROM detalle_ventas dv
                    JOIN productos p
                    ON dv.producto_id = p.producto_id
                    JOIN ventas v
                    ON dv.venta_id = v.venta_id
                    WHERE DATE(v.fecha_entrega) = %s AND v.estado = 'Entregado'
                    GROUP BY p.nombre
                    
                    UNION ALL
                    
                    SELECT p.nombre, COALESCE(SUM(dm.cantidad),0) AS vendidos
                    FROM detalle_mensajerias dm
                    JOIN productos p
                    ON dm.producto_id = p.producto_id
                    JOIN mensajerias m
                    ON dm.mensajeria_id = m.mensajeria_id
                    WHERE DATE(m.fecha_envio) = %s AND m.estado <> 'Cancelado' AND m.estado <> 'Pendiente'
                    GROUP BY p.nombre) t
                    GROUP BY nombre
                    ORDER BY vendidos DESC
                   """, (fecha, fecha,))
    filas = cursor.fetchall()
    conn.close()
    return filas  

def ganancias_fecha_pedidos(fecha):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("""
                    SELECT COALESCE(SUM((dv.precio_unitario - dv.costo) * dv.cantidad),0)
                    FROM detalle_ventas dv
                    JOIN productos p
                    ON dv.producto_id = p.producto_id
                    JOIN ventas v
                    ON dv.venta_id = v.venta_id
                    WHERE DATE(v.fecha_entrega) = %s AND v.estado = 'Entregado'
                   """, (fecha,))
    filas = cursor.fetchone()
    conn.close()
    return filas

def reportes_fecha_mensajerias(fecha):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("""
                   SELECT COALESCE(SUM(total),0) AS total_dia, COUNT(*) cantidad
                   FROM mensajerias
                   WHERE DATE(fecha_envio) = %s AND estado <> 'Cancelado' AND estado <> 'Pendiente'
                   """, (fecha,))
    filas = cursor.fetchone()
    conn.close()
    return filas

def ganancias_fecha_mensajerias(fecha):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("""
                    SELECT COALESCE(SUM((dm.precio_unitario - dm.costo) * dm.cantidad),0)
                    FROM detalle_mensajerias dm
                    JOIN productos p
                    ON dm.producto_id = p.producto_id
                    JOIN mensajerias m
                    ON dm.mensajeria_id = m.mensajeria_id
                    WHERE DATE(m.fecha_envio) = %s AND m.estado <> 'Cancelado' AND m.estado <> 'Pendiente'
                   """, (fecha,))
    filas = cursor.fetchone()
    conn.close()
    return filas

def reportes_entre_pedidos(fecha_in, fecha_fin):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("""
                   SELECT COALESCE(SUM(total),0) AS total_dia, COUNT(*) cantidad
                   FROM ventas
                   WHERE (fecha_entrega BETWEEN %s AND %s) AND estado = 'Entregado'
                   """, (fecha_in, fecha_fin,))
    filas = cursor.fetchone()
    conn.close()
    return filas

def productos_entre_vendidos(fecha_in, fecha_fin):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("""
                    SELECT nombre, COALESCE(SUM(vendidos),0) AS vendidos   
                    FROM (SELECT p.nombre, COALESCE(SUM(dv.cantidad),0) AS vendidos
                    FROM detalle_ventas dv
                    JOIN productos p
                    ON dv.producto_id = p.producto_id
                    JOIN ventas v
                    ON dv.venta_id = v.venta_id
                    WHERE (v.fecha_entrega BETWEEN %s AND %s) AND v.estado = 'Entregado'
                    GROUP BY p.nombre
                    
                    UNION ALL
                    
                    SELECT p.nombre, COALESCE(SUM(dm.cantidad),0) AS vendidos
                    FROM detalle_mensajerias dm
                    JOIN productos p
                    ON dm.producto_id = p.producto_id
                    JOIN mensajerias m
                    ON dm.mensajeria_id = m.mensajeria_id
                    WHERE (m.fecha_envio BETWEEN %s AND %s) AND m.estado <> 'Cancelado' AND m.estado <> 'Pendiente'
                    GROUP BY p.nombre) t
                    GROUP BY nombre
                    ORDER BY vendidos DESC
                   """, (fecha_in, fecha_fin, fecha_in, fecha_fin,))
    filas = cursor.fetchall()
    conn.close()
    return filas  

def ganancias_entre_pedidos(fecha_in, fecha_fin):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("""
                    SELECT COALESCE(SUM((dv.precio_unitario - dv.costo) * dv.cantidad),0)
                    FROM detalle_ventas dv
                    JOIN productos p
                    ON dv.producto_id = p.producto_id
                    JOIN ventas v
                    ON dv.venta_id = v.venta_id
                    WHERE (v.fecha_entrega BETWEEN %s AND %s) AND v.estado = 'Entregado'
                   """, (fecha_in, fecha_fin,))
    filas = cursor.fetchone()
    conn.close()
    return filas

def reportes_entre_mensajerias(fecha_in, fecha_fin):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("""
                   SELECT COALESCE(SUM(total),0) AS total_dia, COUNT(*) cantidad
                   FROM mensajerias
                   WHERE (fecha_envio BETWEEN %s AND %s) AND estado <> 'Cancelado' AND estado <> 'Pendiente'
                   """, (fecha_in, fecha_fin,))
    filas = cursor.fetchone()
    conn.close()
    return filas

def ganancias_entre_mensajerias(fecha_in, fecha_fin):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("""
                    SELECT COALESCE(SUM((dm.precio_unitario - dm.costo) * dm.cantidad),0)
                    FROM detalle_mensajerias dm
                    JOIN productos p
                    ON dm.producto_id = p.producto_id
                    JOIN mensajerias m
                    ON dm.mensajeria_id = m.mensajeria_id
                    WHERE (m.fecha_envio BETWEEN %s AND %s)  AND m.estado <> 'Cancelado' AND m.estado <> 'Pendiente'
                   """, (fecha_in, fecha_fin,))
    filas = cursor.fetchone()
    conn.close()
    return filas

def productos_ganan_mas(fecha_in, fecha_fin):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("""
                    SELECT nombre, SUM(ganancias) AS ganancias, SUM(vendidos) AS vendidos   
                    FROM (SELECT p.nombre, SUM((dv.precio_unitario - dv.costo) * dv.cantidad) AS ganancias, SUM(dv.cantidad) AS vendidos
                    FROM detalle_ventas dv
                    JOIN productos p
                    ON dv.producto_id = p.producto_id
                    JOIN ventas v
                    ON dv.venta_id = v.venta_id
                    WHERE (v.fecha_entrega BETWEEN %s AND %s) AND v.estado = 'Entregado'
                    GROUP BY p.nombre
                    
                    UNION ALL
                    
                    SELECT p.nombre, SUM((dm.precio_unitario - dm.costo) * dm.cantidad) AS ganancias, SUM(dm.cantidad) AS vendidos
                    FROM detalle_mensajerias dm
                    JOIN productos p
                    ON dm.producto_id = p.producto_id
                    JOIN mensajerias m
                    ON dm.mensajeria_id = m.mensajeria_id
                    WHERE (m.fecha_envio BETWEEN %s AND %s) AND m.estado <> 'Cancelado' AND m.estado <> 'Pendiente'
                    GROUP BY p.nombre) t
                    GROUP BY nombre
                    ORDER BY ganancias DESC
                   """, (fecha_in, fecha_fin, fecha_in, fecha_fin,))
    filas = cursor.fetchall()
    conn.close()
    return filas