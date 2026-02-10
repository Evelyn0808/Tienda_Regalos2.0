from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# --- INVENTARIO VIP (Solo las 7 fotos que subiste) ---
inventario = [
    {
        "id": 1, 
        "nombre": "Ramo Hello Kitty + Esfero", 
        "categoria": "Detalles", 
        "precio": 3.00, 
        "detalle": "Hermoso detalle fucsia de Hello Kitty. Incluye esfero decorado, mariposa brillante y pinza de flor.", 
        "celular": "0986169849",
        "imagen": "ramo.jpg"
    },
    {
        "id": 2, 
        "nombre": "Ramo Stitch + Esfero", 
        "categoria": "Detalles", 
        "precio": 3.00, 
        "detalle": "Hermoso detalle azul de Stitch. Incluye esfero decorado, mariposa brillante y pinza de flor.", 
        "celular": "0986169849",
        "imagen": "ramo_stitch.jpg"
    },
    {
        "id": 3, 
        "nombre": "Ramo Kuromi + Esfero", 
        "categoria": "Detalles", 
        "precio": 3.00, 
        "detalle": "Hermoso detalle morado de Kuromi. Incluye esfero decorado, mariposa brillante y pinza de flor.", 
        "celular": "0986169849",
        "imagen": "ramo_kuromi.jpg"
    },
    {
        "id": 4, 
        "nombre": "Ramo Spider-Man Deluxe", 
        "categoria": "Detalles", 
        "precio": 8.00, 
        "detalle": "¡Edición Especial! Ramo de rosas eternas azules y rojas, detalles de telaraña y envoltura de cómic Spidey.", 
        "celular": "0986169849",
        "imagen": "ramo_spiderman.jpg"
    },
    {
        "id": 5, 
        "nombre": "Ramo Amor Premium", 
        "categoria": "Detalles", 
        "precio": 5.00, 
        "detalle": "Ramo rojo apasionado con globo metálico, rosas eternas y chocolates (Bon o Bon/Volcán). ¡El más completo!", 
        "celular": "0986169849",
        "imagen": "ramo_amor.jpg"
    },
    {
        "id": 6, 
        "nombre": "Ramo Dulce Perrito", 
        "categoria": "Detalles", 
        "precio": 3.00, 
        "detalle": "Tierno perrito con globo 'Te Amo' y full chocolates (Choco Plus, Volcán, Barito).", 
        "celular": "0986169849",
        "imagen": "ramo_perrito.jpg"
    },
    {
        "id": 7, 
        "nombre": "Rosa Eterna Individual", 
        "categoria": "Detalles", 
        "precio": 1.50, 
        "detalle": "Detalle delicado: Una rosa eterna roja con mariposa plateada y envoltura de puntos. ¡El precio más bajo!", 
        "celular": "0986169849",
        "imagen": "rosa_mini.jpg"
    }
]

@app.route('/')
def home():
    return render_template('index.html', productos=inventario)

@app.route('/buscar')
def buscar():
    query = request.args.get('q', '').lower()
    resultados = [p for p in inventario if query in p['nombre'].lower() or query in p['categoria'].lower()]
    return jsonify(resultados)

if __name__ == '__main__':
    app.run(debug=True)