from telegram import Update, ReplyKeyboardMarkup, InlineKeyboardMarkup, InlineKeyboardButton
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, CallbackQueryHandler, filters, ContextTypes

TOKEN = "7980320444:AAHXklMHl0EZjSpOK-M5SRwChHuqEuvyQxs"

cars = [
    {
        "id": 1,
        "title": "Nexia 3",
        "year": "2020",
        "price": "95 mln",
        "city": "Toshkent",
        "desc": "1.5 motor, mexanika, holati yaxshi"
    },
    {
        "id": 2,
        "title": "Cobalt",
        "year": "2021",
        "price": "110 mln",
        "city": "Samarqand",
        "desc": "1.5 motor, avtomat, 40 ming km"
    },
    {
        "id": 3,
        "title": "Gentra",
        "year": "2019",
        "price": "105 mln",
        "city": "Andijon",
        "desc": "Mexanika, gaz yo‘q, ideal"
    },
    {
        "id": 4,
        "title": "Malibu",
        "year": "2022",
        "price": "320 mln",
        "city": "Toshkent",
        "desc": "Turbo, full komplekt"
    },
    {
        "id": 5,
        "title": "Spark",
        "year": "2018",
        "price": "75 mln",
        "city": "Farg‘ona",
        "desc": "Yoqilg‘i tejamkor"
    },
    {
        "id": 6,
        "title": "Tracker",
        "year": "2023",
        "price": "280 mln",
        "city": "Toshkent",
        "desc": "Yangi, 0 km"
    },
    {
        "id": 7,
        "title": "Lacetti",
        "year": "2017",
        "price": "85 mln",
        "city": "Namangan",
        "desc": "Mexanika, yaxshi holatda"
    },
    {
        "id": 8,
        "title": "Captiva",
        "year": "2020",
        "price": "210 mln",
        "city": "Buxoro",
        "desc": "Oilaviy mashina"
    },
    {
        "id": 9,
        "title": "Onix",
        "year": "2023",
        "price": "190 mln",
        "city": "Toshkent",
        "desc": "Avtomat, yangi model"
    },
    {
        "id": 10,
        "title": "Equinox",
        "year": "2021",
        "price": "260 mln",
        "city": "Nukus",
        "desc": "AWD, toza holat"
    },
    {
        "id": 11,
        "title": "Matiz",
        "year": "2015",
        "price": "55 mln",
        "city": "Qarshi",
        "desc": "Arzon va tejamkor"
    },
    {
        "id": 12,
        "title": "Damas",
        "year": "2019",
        "price": "90 mln",
        "city": "Jizzax",
        "desc": "Biznes uchun qulay"
    },
    {
        "id": 13,
        "title": "Labo",
        "year": "2018",
        "price": "88 mln",
        "city": "Guliston",
        "desc": "Yuk tashish uchun"
    },
    {
        "id": 14,
        "title": "Tahoe",
        "year": "2022",
        "price": "750 mln",
        "city": "Toshkent",
        "desc": "Premium SUV"
    },
    {
        "id": 15,
        "title": "Epica",
        "year": "2016",
        "price": "95 mln",
        "city": "Xiva",
        "desc": "Keng salon"
    },
    {
        "id": 16,
        "title": "Orlando",
        "year": "2019",
        "price": "170 mln",
        "city": "Urganch",
        "desc": "7 o‘rinli"
    },
    {
        "id": 17,
        "title": "Aveo",
        "year": "2014",
        "price": "65 mln",
        "city": "Qo‘qon",
        "desc": "Ishonchli"
    },
    {
        "id": 18,
        "title": "Trailblazer",
        "year": "2023",
        "price": "820 mln",
        "city": "Toshkent",
        "desc": "Premium komplekt"
    },
    {
        "id": 19,
        "title": "Cruze",
        "year": "2018",
        "price": "140 mln",
        "city": "Samarqand",
        "desc": "Sport ko‘rinish"
    },
    {
        "id": 20,
        "title": "Kia K5",
        "year": "2022",
        "price": "360 mln",
        "city": "Toshkent",
        "desc": "Avtomat, komfort"
    },
    {
        "id": 21,
        "title": "Mercedes S-Class",
        "year": "2024",
        "price": "1 so‘m 😄",
        "city": "Toshkent",
        "desc": "Luxury, full komplekt, hazil narx 😎"
    },
    {
        "id": 22,
        "title": "BMW 7 Series",
        "year": "2024",
        "price": "100 mlrd 😎",
        "city": "Toshkent",
        "desc": "Premium sedan, hazil narx 🔥"
    },
]

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [["🚗 Mashinalar", "➕ Mashina qo‘shish"]]
    await update.message.reply_text(
        "🚘 Mashina bozor botiga xush kelibsiz!",
        reply_markup=ReplyKeyboardMarkup(keyboard, resize_keyboard=True)
    )

async def show_cars(update: Update, context: ContextTypes.DEFAULT_TYPE):
    buttons = []
    for car in cars:
        buttons.append([InlineKeyboardButton(
            f"{car['title']} | {car['price']}",
            callback_data=str(car["id"])
        )])
    await update.message.reply_text(
        "Mashinalar ro‘yxati:",
        reply_markup=InlineKeyboardMarkup(buttons)
    )

async def car_detail(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    car_id = int(query.data)

    car = next((c for c in cars if c["id"] == car_id), None)
    if car:
        text = (
            f"🚗 *{car['title']}*\n\n"
            f"📅 Yili: {car['year']}\n"
            f"💰 Narxi: {car['price']}\n"
            f"📍 Shahar: {car['city']}\n"
            f"📝 Tavsif: {car['desc']}"
        )
        await query.message.reply_text(text, parse_mode="Markdown")

async def add_car(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data["adding"] = True
    await update.message.reply_text("Mashina yozing:\nMasalan: Cobalt | 2022 | 120 mln | Toshkent | Avtomat")

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if context.user_data.get("adding"):
        parts = update.message.text.split("|")
        if len(parts) >= 4:
            cars.append({
                "id": len(cars) + 1,
                "title": parts[0].strip(),
                "year": parts[1].strip(),
                "price": parts[2].strip(),
                "city": parts[3].strip(),
                "desc": parts[4].strip() if len(parts) > 4 else "Ma’lumot yo‘q"
            })
            context.user_data["adding"] = False
            await update.message.reply_text("✅ Mashina qo‘shildi!")
        else:
            await update.message.reply_text("❌ Format noto‘g‘ri. Masalan:\nCobalt | 2022 | 120 mln | Toshkent | Avtomat")

    elif update.message.text == "🚗 Mashinalar":
        await show_cars(update, context)
    elif update.message.text == "➕ Mashina qo‘shish":
        await add_car(update, context)

app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
app.add_handler(CallbackQueryHandler(car_detail))
app.run_polling()
