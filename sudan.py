import telebot
from telebot import types

API_TOKEN = '8620481939:AAG1M2pLRqD8BDzKt07sJjseOHeoovsQUGY'
ADMIN_ID = '6720412852' # ده الآيدي بتاعك عشان الرسايل تجيك
bot = telebot.TeleBot(API_TOKEN)

USD_TO_SDG = 2600 
GOLD_PRICE = 58000 # سعر جرام الذهب التقريبي

@bot.message_handler(commands=['start'])
def start(message):
    markup = types.ReplyKeyboardMarkup(row_width=2, resize_keyboard=True)
    markup.add('💹 حاسبة العملات', '🏆 سعر الذهب اليوم', '💳 طلب شحن رصيد', '📞 تواصل مع المبرمج')
    bot.reply_to(message, '🇸🇩 مرحباً بك في بوت الخدمات المتكامل\nاختر الخدمة من الأزرار بالأسفل:', reply_markup=markup)

@bot.message_handler(func=lambda m: True)
def handle(m):
    if m.text == '📊 أسعار اليوم':
        bot.reply_to(m, f'📈 السعر المعتمد الآن:\nالدولار = {USD_TO_SDG} ج.س')
    elif m.text == '🏆 سعر الذهب اليوم':
        bot.reply_to(m, f'💰 سعر جرام الذهب عيار 21 اليوم تقريباً: {GOLD_PRICE:,} جنيه سوداني.')
    elif m.text == '💹 حاسبة العملات':
        bot.reply_to(m, 'أرسل لي المبلغ بالدولار (أرقام فقط) وسأحسبه لك بالجنيه:')
    elif m.text == '📞 تواصل مع المبرمج':
        bot.reply_to(m, 'اكتب رسالتك الآن وسأقوم بإرسالها للمبرمج فوراً.')
        bot.register_next_step_handler(m, send_to_admin)
    elif m.text.isdigit():
        result = int(m.text) * USD_TO_SDG
        bot.reply_to(m, f'✅ الحساب:\n{int(m.text):,} دولار = {result:,} جنيه سوداني 🇸🇩')
    else:
        bot.reply_to(m, 'استخدم الأزرار بالأسفل للخدمات.')

def send_to_admin(message):
    bot.send_message(ADMIN_ID, f'🔔 رسالة جديدة من زبون:\nالاسم: {message.from_user.first_name}\nالرسالة: {message.text}')
    bot.reply_to(message, '✅ تم إرسال رسالتك للإدارة، سيردون عليك قريباً.')

print('تم تحديث البوت للنسخة الشاملة!')
bot.polling()
