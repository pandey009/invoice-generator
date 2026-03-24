from flask import Flask, render_template, request, send_file, jsonify
from generator import InvoiceGenerator
import os
import uuid

app = Flask(__name__)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
INVOICE_DIR = os.path.join(BASE_DIR, 'invoices')

if not os.path.exists(INVOICE_DIR):
    os.makedirs(INVOICE_DIR)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/generate', methods=['POST'])
def generate():
    try:
        data = request.json
        client_data = {
            'name': data.get('client_name'),
            'address': data.get('client_address'),
            'email': data.get('client_email')
        }
        
        items = data.get('items', [])
        validated_items = []
        for item in items:
            try:
                qty = float(item.get('qty', 0))
                price = float(item.get('price', 0))
                if qty > 0 and price > 0:
                    validated_items.append({
                        'desc': item.get('desc', 'Item'),
                        'qty': qty,
                        'price': price
                    })
            except (ValueError, TypeError):
                continue

        if not validated_items:
            return jsonify({'success': False, 'error': 'No valid items provided'})

        invoice_id = f"INV-{uuid.uuid4().hex[:6].upper()}"
        filename = f"{invoice_id}.pdf"
        filepath = os.path.join(INVOICE_DIR, filename)
        
        gen = InvoiceGenerator()
        gen.create_invoice(client_data, validated_items, invoice_id, filepath)
        
        return jsonify({'success': True, 'invoice_id': invoice_id, 'download_url': f'/download/{filename}'})
    except Exception as e:
        import traceback
        print(traceback.format_exc())
        return jsonify({'success': False, 'error': str(e)})

@app.route('/download/<filename>')
def download(filename):
    return send_file(os.path.join(INVOICE_DIR, filename), as_attachment=True)

if __name__ == '__main__':
    app.run(debug=True, port=5002)
