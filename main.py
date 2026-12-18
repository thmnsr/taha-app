import flet as ft
import json, os
from datetime import datetime
FILE = "customers.json"
def load():
    if os.path.exists(FILE):
        with open(FILE, encoding="utf-8") as f:
            return json.load(f)
    return {}
def save(data):
    with open(FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False)
def main(page: ft.Page):
    page.title = "ص دكتور طه إسماعيل"
    page.rtl = True
    page.scroll = ft.ScrollMode.AUTO
    customers = load()
    name_input = ft.TextField(label="اسم العميل", expand=True)
    amount_input = ft.TextField(label="المبلغ", keyboard_type=ft.KeyboardType.NUMBER, expand=True)
    pay_inputs = {}
    list_col = ft.Column()
    def now():
        return datetime.now().strftime("%Y-%m-%d %H:%M")
    def refresh():
        list_col.controls.clear()
        total = sum(c['balance'] for c in customers.values())
        total_text.value = f"إجمالي اللي ليك: {total} جنيه"
        for name, c in customers.items():
            pay_field = ft.TextField(label="دفع كام؟", keyboard_type=ft.KeyboardType.NUMBER, width=120)
            pay_inputs[name] = pay_field
            hist = "\n".join(c.get('history', [])[-5:][::-1]) or "لسه مفيش عمليات"
            card = ft.Card(content=ft.Container(content=ft.Column([
                ft.Text(f"{name} - عليه: {c['balance']} جنيه", weight=ft.FontWeight.BOLD, size=18),
                ft.Row([pay_field, ft.ElevatedButton("دفع ✅", on_click=lambda e, n=name: do_pay(n))]),
                ft.Text(f"📋 سجل العمليات:\n{hist}"),
                ft.TextButton("حذف العميل 🗑️", on_click=lambda e, n=name: do_delete(n)),
            ]), padding=12))
            list_col.controls.append(card)
        page.update()
    def do_add(e):
        name = name_input.value.strip()
        if not name or not amount_input.value: return
        amt = float(amount_input.value)
        if name not in customers:
            customers[name] = {'balance': 0, 'history': []}
        customers[name]['balance'] += amt
        customers[name]['history'].append(f"➕ دين {amt} جنيه - {now()}")
        save(customers)
        name_input.value = ""; amount_input.value = ""
        refresh()
    def do_pay(name):
        field = pay_inputs[name]
        if not field.value: return
        amt = float(field.value)
        customers[name]['balance'] -= amt
        customers[name]['history'].append(f"✅ دفع {amt} جنيه - {now()}")
        save(customers)
        field.value = ""
        refresh()
    def do_delete(name):
        del customers[name]
        save(customers)
        refresh()
    total_text = ft.Text(size=20, weight=ft.FontWeight.BOLD)
    page.add(
        ft.Text("💰 دكتور طه منصور", size=28, weight=ft.FontWeight.BOLD),
        total_text,
        ft.Row([name_input, amount_input]),
        ft.ElevatedButton("➕ إضافة دين", on_click=do_add, width=200),
        ft.Divider(),
        list_col
    )
    refresh()
ft.run(main)
