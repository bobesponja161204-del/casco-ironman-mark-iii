# Casco Iron Man Mark III · Mecanismo de apertura

Un microservo SG90 a cada lado mueve la careta mediante dos brazos paralelos y una biela. El prototipo permite estudiar cómo alojar el accionamiento bajo la coronilla y mantener sincronizados ambos lados durante un giro de **0° a 64°**.

![Esquema lateral de la transmisión a 0, 32 y 64 grados](recorrido.svg)

> **Prototipo de banco.** El movimiento se ha estudiado en CAD. Falta validar el montaje físico, las holguras, el par disponible, la protección de los pivotes y la liberación sin energía. En el estudio de talla, la carcasa y las tapas invadían el volumen de referencia de la cabeza. Haz las pruebas sobre un soporte, sin llevar puesto el casco.

## Archivos

- [Descargar las 18 piezas STL](mecanismo-STL.zip) · nueve piezas por lado, identificadas con A y B. Las cotas están en milímetros.
- [Consultar las dimensiones](dimensiones.csv) · tamaño exterior de cada pieza tal como se exportó para impresión.
- [Calcular el recorrido](recorrido.py) · coordenadas de los extremos de la biela a intervalos de un grado.
- [Comprobar el paquete](comprobar.py) · verifica el inventario, las dimensiones exteriores y las longitudes del mecanismo.

## Prueba rápida

Descarga el repositorio completo y abre una terminal en la carpeta que contiene este archivo. Deja el ZIP de las piezas sin extraer para la comprobación. Solo necesitas Python 3.9 o posterior, sin paquetes externos.

```sh
python comprobar.py
python recorrido.py > barrido.csv
```

La primera orden debe informar de 18 archivos STL, 65 posiciones y una distancia de 76,1052 mm entre centros. La segunda genera una tabla con una fila por posición. El modelo plano calcula la trayectoria ideal, sin simular el juego de las uniones ni las colisiones.

## Geometría

En el plano YZ, el eje de la careta está en P = (88, 26) mm y el del servo en Q = (92, −50) mm. Los brazos de 10 mm parten de 225° y giran el mismo ángulo. Al restar la apertura a la fase inicial, ambos extremos móviles se desplazan por igual y la biela conserva su orientación. La fase del modelo es una referencia geométrica, no una orden para el servo.

## Montaje de un lado

| Piezas STL por lado | Función |
| --- | --- |
| Soporte_eje, Brazo_careta y Arandela_eje | Forman el pivote de la careta con un casquillo de 3,8 mm y un tornillo M3×12. |
| Base_servo_1 y Base_servo_2 | Sostienen el SG90 bajo la coronilla. Comprueba los 28 mm nominales entre tornillos de las orejas. |
| Adaptador_servo | Se fija al brazo original del servo. Verifica los dos pilotos a 3,7 mm del centro. |
| Biela y Casquillo_biela_1 y 2 | Unen ambos brazos con dos tornillos M3×6 de cabeza baja y casquillos de 3,18 mm. |

Presenta las piezas antes de fijarlas. Comprueba que ambos ejes de la careta estén alineados y que las bielas giren libremente con los tornillos apretados contra los casquillos. Recorre el arco a mano con los servos desacoplados. Ensaya cada servo por separado y calibra el giro en espejo antes de acoplar los dos.

## Alcance y créditos

Este proyecto independiente de aficionados publica el mecanismo interior y las herramientas de cálculo. La referencia de ajuste fue *Iron Man Helmet MK3/MK4/MK7/MK2* de mirkobuilt3D, basada en el [diseño de max7th](https://www.thingiverse.com/thing:4599252). La carcasa, la careta, los archivos originales de terceros y los ensamblajes que los incorporan quedan fuera de esta distribución.

El repositorio se publica sin licencia de reutilización.
