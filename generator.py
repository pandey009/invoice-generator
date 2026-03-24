from fpdf import FPDF
import datetime
import os

class InvoiceGenerator(FPDF):
    def header(self):
        self.set_font('helvetica', 'B', 15)
        self.cell(0, 10, 'INVOICE', border=0, new_x="LMARGIN", new_y="NEXT", align='R')
        self.ln(5)

    def footer(self):
        self.set_y(-15)
        self.set_font('helvetica', 'I', 8)
        self.cell(0, 10, f'Page {self.page_no()}', border=0, align='C')

    def create_invoice(self, client_data, items, invoice_id, output_path):
        self.add_page()
        
        # Company Info
        self.set_font('helvetica', 'B', 12)
        self.cell(100, 10, 'Your Company Name', border=0, new_x="LMARGIN", new_y="NEXT")
        self.set_font('helvetica', '', 10)
        self.cell(100, 5, '123 Business Street', border=0, new_x="LMARGIN", new_y="NEXT")
        self.cell(100, 5, 'City, State, Zip', border=0, new_x="LMARGIN", new_y="NEXT")
        self.ln(10)

        # Client Info
        self.set_font('helvetica', 'B', 10)
        self.cell(100, 10, 'BILL TO:', border=0)
        self.cell(0, 10, 'INVOICE DETAILS:', border=0, new_x="LMARGIN", new_y="NEXT")
        
        self.set_font('helvetica', '', 10)
        # Remember current Y position to align with Invoice #
        y_before = self.get_y()
        self.multi_cell(100, 5, client_data['name'] + "\n" + client_data['address'] + "\n" + client_data['email'], border=0)
        y_after = self.get_y()
        
        # Move back up to align Invoice details
        self.set_xy(110, y_before)
        self.cell(0, 5, f'Invoice #: {invoice_id}', border=0, new_x="LMARGIN", new_y="NEXT")
        self.set_x(110)
        self.cell(0, 5, f'Date: {datetime.date.today()}', border=0, new_x="LMARGIN", new_y="NEXT")
        
        # Ensure we are below the multi_cell for the table
        self.set_y(max(y_after, self.get_y()) + 10)

        # Table Header
        self.set_fill_color(240, 240, 240)
        self.set_font('helvetica', 'B', 10)
        self.cell(120, 10, 'Description', border=1, align='C', fill=True)
        self.cell(30, 10, 'Quantity', border=1, align='C', fill=True)
        self.cell(40, 10, 'Price', border=1, new_x="LMARGIN", new_y="NEXT", align='C', fill=True)

        # Table Items
        self.set_font('helvetica', '', 10)
        total = 0
        for item in items:
            self.cell(120, 10, item['desc'], border=1)
            self.cell(30, 10, str(item['qty']), border=1, align='C')
            self.cell(40, 10, f'Rs. {item["price"]:.2f}', border=1, new_x="LMARGIN", new_y="NEXT", align='R')
            total += item['qty'] * item['price']

        self.ln(5)
        self.set_font('helvetica', 'B', 12)
        self.cell(150, 10, 'Total:', border=0, align='R')
        self.cell(40, 10, f'Rs. {total:.2f}', border=1, new_x="LMARGIN", new_y="NEXT", align='R')

        # Notes
        self.ln(10)
        self.set_font('helvetica', 'I', 9)
        self.multi_cell(0, 5, 'Thank you for your business! Please make payment within 15 days.')

        self.output(output_path)
        return output_path

if __name__ == "__main__":
    gen = InvoiceGenerator()
    client = {'name': 'Satyam Pandey', 'address': 'Varanasi, India', 'email': 'user@example.com'}
    items = [
        {'desc': 'Web Development Services', 'qty': 1, 'price': 50000},
        {'desc': 'Cloud Hosting (Monthly)', 'qty': 2, 'price': 2500}
    ]
    gen.create_invoice(client, items, 'INV-1001', '/Users/satyampandey/.gemini/antigravity/scratch/invoice-generator/invoices/test.pdf')
