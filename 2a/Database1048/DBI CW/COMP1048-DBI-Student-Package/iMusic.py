# Name:Lirui Sun
# Student ID:20809607
# References (list any resources you've used in developing the code)

import csv
import sqlite3
from datetime import date
from pathlib import Path

from flask import (
    Flask,
    flash,
    redirect,
    render_template,
    request,
    url_for,
)

app = Flask(__name__)
app.secret_key = 'I-love-DBI-coursework'

BASE_DIR = Path(__file__).resolve().parent
UPLOAD_FOLDER = BASE_DIR / 'uploads'
DB_FILE = BASE_DIR / 'data/iMusic.db'

REQUIRED_COLUMNS = ('OrderRef', 'CustomerId', 'TrackId', 'Quantity')
SORT_COLUMNS = {
    'InvoiceId': 'i.InvoiceId',
    'CustomerName': 'CustomerName',
    'InvoiceDate': 'i.InvoiceDate',
    'Total': 'i.Total',
}
SORT_ORDERS = {'ASC': 'ASC', 'DESC': 'DESC'}

@app.route('/import/', methods=['GET', 'POST'])
def import_route():
    """
    This function is completed for you - you do not need to modify it.

    GET:  Renders the import page.
    POST: Saves the uploaded CSV file and calls import_invoices() with its path.
          When import_invoices() returns a value, the import is considered
          successful: a success message is flashed and the user is redirected
          to the invoices page. Otherwise the user is redirected back to the
          import page, where the message flashed by import_invoices() is shown.

    Returns:
        - Renders the import.html template on GET.
        - Redirects after processing the uploaded file on POST.
    """
    if request.method == 'POST':
        file = request.files.get('file')

        if not file:
            flash('No file selected. Please upload a valid file.', 'warning')
            return redirect(url_for('import_route'))

        UPLOAD_FOLDER.mkdir(parents=True, exist_ok=True)
        uploaded_file_path = UPLOAD_FOLDER / 'Orders.csv'
        file.save(uploaded_file_path)

        invoices_created = import_invoices(uploaded_file_path)
        if invoices_created is not None:
            flash('Import completed successfully', 'success')
    
            return redirect('/invoices/')

        return redirect(url_for('import_route'))

    return render_template('import.html')


def import_invoices(csv_path):
    """
    Import invoices from the CSV file at csv_path.

    Args:
        csv_path (Path): The path to the uploaded CSV file.

    Returns:
        int: The number of invoices created, if the file is valid.
        None: If the file is invalid. A message must be flashed in this case
              and nothing may be written to the database.
    """

    def invalid(message):
        """Flash one validation message and signal failure."""
        flash(message, 'danger')
        return None

    with open(csv_path, newline='', encoding='utf-8-sig') as csv_file:
        reader = csv.reader(csv_file)

        try:
            header = next(reader)
        except StopIteration:
            return invalid('Invalid file format')

        column_indexes = {}
        for column in REQUIRED_COLUMNS:
            positions = [index for index, name in enumerate(header) if name == column]
            if len(positions) != 1:
                return invalid('Invalid file format')
            column_indexes[column] = positions[0]

        rows = []
        for row in reader:
            if not any(value.strip() for value in row):
                continue
            if len(row)!=len(header):
                return invalid('Invalid file format')


            values = {
                column: row[index].strip()
                for column, index in column_indexes.items()
            }

            if not values['OrderRef']:
                return invalid('Invalid file format')

            quantity = values['Quantity']
            if not (quantity.isascii() and quantity.isdigit()):
                return invalid('Invalid file format')
            if int(quantity) < 1:
                return invalid('Invalid file format')

            rows.append(
                {
                    'order_ref': values['OrderRef'],
                    'customer_id': values['CustomerId'],
                    'track_id': values['TrackId'],
                    'quantity': int(quantity),
                }
            )

        if not rows:
            return invalid('Invalid file format')

    conn = None
    try:
        conn = sqlite3.connect(DB_FILE)
        conn.row_factory = sqlite3.Row
        cur = conn.cursor()

        cur.execute('SELECT CustomerId, City, Country FROM Customer')
        customer_rows = cur.fetchall()
        customers = {
            row['CustomerId']: (row['City'], row['Country'])
            for row in customer_rows
        }

        cur.execute('SELECT TrackId, UnitPrice FROM Track')
        track_rows = cur.fetchall()
        tracks = {
            row['TrackId']: row['UnitPrice']
            for row in track_rows
        }

        for row in rows:
            customer_text = row['customer_id']
            if not (customer_text.isascii() and customer_text.isdigit()):
                return invalid('Invalid customer ID')
            customer_id = int(customer_text)
            if customer_id not in customers:
                return invalid('Invalid customer ID')
            row['customer_id'] = customer_id

            track_text = row['track_id']
            if not (track_text.isascii() and track_text.isdigit()):
                return invalid('Invalid track ID')
            track_id = int(track_text)
            if track_id not in tracks:
                return invalid('Invalid track ID')
            row['track_id'] = track_id

        orders = {}
        for row in rows:
            order_ref = row['order_ref']
            if order_ref in orders:
                order = orders[order_ref]
                if order['customer_id'] != row['customer_id']:
                    return invalid('Conflicting customers')
            else:
                order = {
                    'customer_id': row['customer_id'],
                    'quantities': {},
                }
                orders[order_ref] = order

            order['quantities'][row['track_id']] = (
                order['quantities'].get(row['track_id'], 0) + row['quantity']
            )

        invoice_date = date.today().isoformat()
        cur.execute('BEGIN TRANSACTION')
        for order in orders.values():
            customer_id = order['customer_id']
            city, country = customers[customer_id]

            lines = []
            total = 0.0
            for track_id, quantity in order['quantities'].items():
                unit_price = tracks[track_id]
                total += unit_price * quantity
                lines.append((track_id, unit_price, quantity))

            cur.execute(
                '''
                INSERT INTO Invoice
                    (CustomerId, InvoiceDate, BillingCity, BillingCountry, Total)
                VALUES (?, ?, ?, ?, ?)
                ''',
                (customer_id, invoice_date, city, country, round(total, 2)),
            )
            invoice_id = cur.lastrowid

            for track_id, unit_price, quantity in lines:
                cur.execute(
                    '''
                    INSERT INTO InvoiceLine (InvoiceId, TrackId, UnitPrice, Quantity)
                    VALUES (?, ?, ?, ?)
                    ''',
                    (invoice_id, track_id, unit_price, quantity),
                )

        conn.commit()
        return len(orders)

    except sqlite3.Error:

        if conn is not None:
            conn.rollback()
        flash('An error occurred while importing invoices.', 'danger')
        return None
    finally:
        if conn is not None:
            conn.close()



@app.route('/invoices/', methods=['GET'])
def invoices():
    """Render the invoice search page."""
    customer_name = request.args.get('customer_name', '').strip()
    sort_by = request.args.get('sort_by', 'InvoiceId')
    sort_order = request.args.get('sort_order', 'ASC')

    if sort_by not in SORT_COLUMNS or sort_order not in SORT_ORDERS:
        flash('Invalid sorting parameters', 'danger')
        return redirect(url_for('invoices'))

    try:
        results = search_invoices(customer_name, sort_by, sort_order)
        summary = get_invoice_summary(customer_name)
    except sqlite3.Error:
        flash('An error occurred while fetching invoices.', 'danger')
        results = []
        summary = {'count': 0, 'total': 0, 'average': 0}

    return render_template(
        'invoices.html',
        customer_name=customer_name,
        sort_by=sort_by,
        sort_order=sort_order,
        invoices=results,
        summary=summary,
    )


def search_invoices(customer_name='', sort_by='InvoiceId', sort_order='ASC'):
    column = SORT_COLUMNS.get(sort_by)
    direction = SORT_ORDERS.get(sort_order)
    if column is None or direction is None:
        raise ValueError('Invalid sorting parameters')

    where = ''
    params = []
    if customer_name:
        where = "WHERE (c.FirstName || ' ' || c.LastName) LIKE ?"
        params.append('%' + customer_name + '%')

    query = f'''
        SELECT
            i.InvoiceId,
            c.FirstName || ' ' || c.LastName AS CustomerName,
            i.InvoiceDate,
            i.Total
        FROM Invoice AS i
        JOIN Customer AS c ON c.CustomerId = i.CustomerId
        {where}
        ORDER BY {column} {direction}, i.InvoiceId ASC
    '''

    conn = None
    try:
        conn = sqlite3.connect(DB_FILE)
        conn.row_factory = sqlite3.Row
        cur = conn.cursor()
        cur.execute(query, params)
        return cur.fetchall()
    finally:
        if conn is not None:
            conn.close()


def get_invoice_summary(customer_name=''):
    where = ''
    params = []
    if customer_name:
        where = "WHERE (c.FirstName || ' ' || c.LastName) LIKE ?"
        params.append('%' + customer_name + '%')

    query = f'''
        SELECT
            COUNT(*) AS count,
            COALESCE(SUM(i.Total), 0) AS total,
            COALESCE(AVG(i.Total), 0) AS average
        FROM Invoice AS i
        JOIN Customer AS c ON c.CustomerId = i.CustomerId
        {where}
    '''

    conn = None
    try:
        conn = sqlite3.connect(DB_FILE)
        conn.row_factory = sqlite3.Row
        cur = conn.cursor()
        cur.execute(query, params)
        row = cur.fetchone()
    finally:
        if conn is not None:
            conn.close()

    return {
        'count': row['count'],
        'total': round(row['total'], 2),
        'average': round(row['average'], 2),
    }


@app.route('/', methods=['GET'])
def index():
    return render_template('index.html')


@app.errorhandler(404)
def page_not_found(e):
    return render_template('error.html', messages=['404: Page not found.']), 404


def main():
    """Run the Flask application."""
    app.run(debug=True, port=5000)


if __name__ == '__main__':
    main()
