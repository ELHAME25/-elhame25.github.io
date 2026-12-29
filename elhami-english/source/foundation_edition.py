"""Build the original Riyadh reader and its explicit, linked learning syllabus."""
import json, re
from pathlib import Path

p = Path(__file__).parent
d = json.loads((p / 'base-language.json').read_text())
book, final = d['book'], d['finalQuestions']

# New scenes develop choices and relationships; they are not Oxford adaptations.
scenes = [
[
(2, """Before he left the platform, Sami heard an announcement and looked at his email again. The interview was on Sunday, not today. He had checked it three times on the journey. Still, he felt late. Beside him, a little boy was asking his father which train was theirs. The father did not look at the crowd. He looked at the sign. Sami moved his bag out of their way and opened the map. The station had more than one line, but he needed only one connection. For the first time that morning, he let a train leave without him. Through its window, he saw his own face, then the face disappeared."""),
(5, """In the old streets, he stopped beside a row of shops. A seller was lifting a metal door while another man carried tea across the road. Sami asked whether Al Murabba was a building. 'A district,' the seller replied. 'You have an address, don't you?' Sami showed him the two advertisements. One had bright photographs and no number on the door. The other had one dark photograph and a clear address. 'Which is better?' Sami asked. The seller laughed. 'For a photograph? The first. For finding the room? The second.' Sami wanted someone to choose for him. Instead, he thanked the man and saved both telephone numbers."""),
(7, """While Noura worked, Sami watched her cut a narrow piece of paper. 'Do you sell new books too?' he asked. 'A few. Most people bring me old ones.' She showed him a book with a child's drawing inside the cover. The customer wanted the drawing kept. A new copy would cost less than the repair, but the drawing would not be in it. 'It has a history,' Sami said. Noura nodded without looking up. He thought of the room advertisements. He had been looking for the best photograph, not the life behind the door. Then his sister called. He turned the camera towards the tables. 'You have found a library already?' she asked. 'I am still looking for a bed,' he said. Noura laughed, and the small shop felt less strange."""),
],
[
(2, """'Is the deposit another month's rent?' Sami asked. Noura shook her head. 'It is separate. Read this part.' He read refundable, then stopped at the next sentence. There were conditions. 'So refundable does not mean I get it back whatever happens?' 'No. We check the room and the payments first.' She gave him a pencil. He marked a small crack beside the cupboard, and she wrote it on the sheet. At first, he felt rude pointing it out. Then she asked him to check the other wall too. In the photograph, that wall had looked white. In the afternoon light, he could see the mark left by a shelf."""),
(4, """He called the owner of the cheaper room. 'Could I pay one month first?' he asked. 'The advertisement says three months,' the man replied. 'I understand. I am asking whether there is another arrangement.' There was a pause. The man offered two months, but the journey would still be long. Sami did not argue. He wrote the new first payment beside the old one. Then he checked his bank balance. He had enough for the nearer room and the deposit, with money left for food and travel. He did not have enough to stop thinking about money. The choice was no longer between a good room and a bad room. It was between two different sets of limits."""),
(6, """On his return walk, a small service road took him away from the entrance he remembered. He reached the right building from the wrong side and had to walk back. Twenty minutes had become thirty. He wrote thirty in his note. His sister called as he was standing by a wall in the shade. 'Send me a picture of the room,' she said. 'You already have it.' 'I want to see you in it.' He turned the camera towards his face instead. Behind him, cars moved through the afternoon light. 'It is small,' he said. 'That is all right,' she replied. 'You are renting a room, not choosing the rest of your life.' He stayed on the call until he reached Noura's door."""),
],
[
(2, """Dima turned the laptop towards him. On the screen was a sentence: I am available at any time. 'That is what I wrote last month,' she said. 'Then they called while I was taking my mother to an appointment.' She deleted the sentence and wrote two time slots. Murad looked up from his book. 'Doesn't that make you look less helpful?' 'It makes my availability clear,' she said. Sami thought about his interview. He had planned to say that he could do anything. Now he wondered what that would tell a manager. Dima closed the laptop gently. 'I don't want to begin a job with a promise I have already broken.'"""),
(4, """Hamad's message was still on Noura's phone. Sami asked whether she had replied. 'Not yet.' 'When did he send it?' 'Last week.' She began to move books from one table to another. Dima stopped her. 'He is asking for a meeting.' 'He has already decided,' Noura said. 'He hasn't said that,' Dima replied. For a moment, nobody spoke. The wall clock sounded very loud. Noura sat down. She had opened this room when her own evenings felt empty. She did not want to explain that to a man carrying a list of bills. At last, she wrote a short reply asking for a meeting before the deadline. She showed it to the others before sending it."""),
(7, """The first arrangement fell apart before they finished writing it. Sami put his name beside three evenings. Dima asked when he would prepare for his new job. 'Later,' he said. 'Which later?' She did not smile. He took the pencil back and removed two evenings. Murad offered one hour after his shift, then asked for a second name beside his. Sometimes a delivery finished late. Noura looked at the spaces left on the page. She wanted to fill them. Instead, she left one evening closed. As they put the chairs away, Sami asked Murad about his course. 'English first,' Murad said. 'Then I want to learn how to plan the deliveries, instead of only driving them.' He opened his book again, and Sami stopped talking."""),
],
[
(1, """There was a practice telephone on Maha's desk. She passed him an old order with the names covered. 'This customer asked for a comfortable chair,' she said. 'What would you ask next?' Sami looked at the price. 'Their budget?' 'Good. What else?' He tried colour, then size. Maha sat in a low chair and tried to reach the desk. Sami understood. A chair could look good and still be wrong for the person using it. He asked how long the customer would sit, and how high the desk was. Maha turned over the order. Someone had written those same questions on the back. 'A requirement is what the customer actually needs,' she said. 'Sometimes you have to help them describe it.'"""),
(4, """Before he called Imad again, Sami wrote three sentences. The first began There has been a misunderstanding. He crossed it out. He had made the promise. He wrote I answered too quickly instead. His hand stayed over the telephone. Maha was helping someone else, and he wanted to wait until she finished. Then he looked at the order date. Waiting would not make the chairs arrive sooner. Imad answered on the second ring. He did not sound angry at first. That made the next few words harder. Sami read his short sentence and waited for the reply. The office around him seemed to become quieter, though nobody had stopped working."""),
(6, """Imad had an appointment with his own manager that afternoon. He needed a reliable update before it. 'Can I tell her the delivery is confirmed?' he asked. 'Not yet,' Sami replied. 'The chairs are available. I have asked for Monday afternoon. I will reply by eleven.' He wrote eleven on a note beside the screen. At ten forty, the supplier sent a time slot. Sami checked the floor and contact details once more, then sent the update. Imad's answer was only one word: Received. Sami had hoped for something warmer. Maha glanced at the note. 'He can go to his meeting now,' she said. Sami removed the note, but kept the corrected order."""),
],
[
(2, """Imad called again while Sami was trying Murad's number. 'I have people coming tomorrow. I cannot keep changing rooms.' Sami wanted to explain the delivery notes, but Imad was still speaking. He let him finish. 'I understand that the course starts tomorrow,' he said. 'I am checking the entrance and the lift. I will give you an update in ten minutes, even if I haven't found a solution yet.' He wrote the time at the top of the page. There were eight minutes left. In the next chair, a colleague asked whether he needed help. Sami passed her the building number and asked her to check for another contact. He kept the telephone free for Murad."""),
(5, """The smaller room had another booking later that day. Imad asked whether they could reschedule the delivery for the next morning instead. Sami checked with Murad. His next morning was full. Nobody could promise an extra van. 'Could we move the empty tables out of the smaller room now?' Sami asked. 'Then the chairs can stay there overnight.' Imad went to ask the centre manager. Sami heard a door close, then several seconds of silence. At last, Imad returned. The manager agreed, but someone had to arrange the tables before the afternoon booking. Imad said he would do it with a colleague. Sami wrote down the new arrangement and read it back. For once, all three people were describing the same room."""),
(7, """At The Corner, Murad showed him the missed calls. 'I was waiting beside a broken lift,' he said. 'Then my next customer called. I couldn't answer everybody.' Sami showed him his own notes. The first line said Driver arrived. It did not say where, or whether anyone had met him. Murad read it, then gave the notebook back. 'Next time I will send the entrance in the first message.' 'And I will ask for it,' Sami said. Across the room, Noura was clearing a table for a study session. She asked them to move their conversation outside. They picked up their things at once. Neither man had noticed the reader trying to work beside them."""),
],
[
(2, """Dima called two of the six people. One could come only after eight. Another wanted to leave before seven. 'We have six replies,' she said, 'but not six people for the same session.' Noura took the telephone to call a friend. Dima put a hand over the list. 'Please don't ask her to come just to help our number.' Noura looked hurt. 'She likes books.' 'Then ask what she wants to do here.' Noura made the call. Her friend wanted a place to read with her son, not a quiet desk alone. Noura wrote children's session beside her name. The number did not change. The meaning of the number did."""),
(5, """They tested one quiet evening before adding more. A man arrived with a child and left when he saw people studying. Noura followed him to the door. 'We have a children's session on another evening,' she said. 'I didn't see that on the poster,' he replied. He showed her his screen. She had put the day in small letters under a large photograph. Back inside, Dima moved the session times to the top of the new poster. Sami asked the readers for feedback as they left. One wanted better light; another needed a place to charge a phone. Nobody asked for the activity he had spent an hour describing online. He put his long description away."""),
(7, """Sami drew two columns in their budget: expected money in, and direct costs. For a full workshop of twelve people, they expected nine hundred riyals from places sold and three hundred in materials. 'Then we have nine hundred for the room?' Noura asked. 'Six hundred,' he replied, moving the material cost across the page. Dima wrote contribution above the difference. They still had the room fee to cover. 'And if the money only covers all the costs?' Murad asked. 'We break even,' Sami said. 'We keep going, but we haven't made a profit.' Noura looked at the paper for a long time. Then she brought out a box of good repair paper that she had planned to use. They added its cost too. The workshop looked less successful on the page, but the paper in the box had not become free."""),
],
[
(2, """Before they opened the proposal, Hamad asked who could speak for the group. Noura answered, then Dima began at the same time. They both stopped. Sami moved the pages into the middle of the table. Noura would explain the room; Dima would explain the schedule; he would go through the figures. Murad listened from the next chair. He had come straight from his shift and still held his keys. Hamad put down his pen. 'Does everyone agree to the cleaning work?' he asked. 'We need their approval first,' Sami said. Noura drew her hand back from the proposal. She had wanted the meeting to end with a yes. Now it would take longer."""),
(4, """Hamad pointed to the lower estimate. 'Who pays the difference?' Noura said she could use her savings. Dima asked how much, and for how long. Noura did not answer. She had repaired books late every evening that week. Her hand hurt when she lifted a heavy cover. 'We cannot put your name beside every risk,' Dima said quietly. Hamad closed his folder. He had expected an argument about the fee, not this conversation. Sami turned to a clean page. They wrote a limit on extra money from the shop and a date to review bookings. If they could not cover the next month's cost, they would speak before the next payment was due. Nobody liked that sentence. They kept it."""),
(6, """'We are doing the cleaning, aren't we?' Noura asked. 'Yes,' Murad replied, 'but what exactly are we cleaning?' Hamad took them to the shared entrance. There were steps, a glass door and a narrow passage beside the shop. Noura had imagined only the steps. Murad asked where they would keep the cleaning things and what time the entrance was quiet. Dima wrote the answers beside the task. They returned to the table with dust on their shoes and a more useful agreement. Hamad marked the reduction on the fee. Sami read it aloud: reduced by two hundred, to one thousand. Then he asked everyone to check their own name on the rota."""),
],
[
(1, """One cancellation arrived with a long message. The woman apologised because her child was ill. Noura began to write that they could keep her money for another workshop. Dima stopped her. 'Offer her the choice.' Noura sent two options: a refund under the agreed terms, or a place on a later date if one was arranged. The woman chose the refund. Sami marked the cancelled place and changed the workshop estimate. The first poster had shown twelve places. Now four names were missing. Noura turned the poster face down before the learners arrived. Then she turned it over again. Eight people were still coming, and they needed to find the door."""),
(5, """When Hamad came to collect the room payment, he brought an invoice. It showed the agreed fee and the amount due. Sami placed it beside the receipt after Noura paid. Murad asked why they needed both. 'The invoice asks for the payment,' Sami said. 'The receipt records that we paid.' Hamad wrote zero beside the outstanding balance. Dima checked the figures against their own record. Nothing was left for new lamps that month. Noura brought a lamp from her desk and put it beside Murad's chair. Then she sat in the room herself while someone else closed the shop. It was the first evening she had spent reading there without getting up to repair something."""),
(7, """At the office meeting, Imad brought a rough plan of the new training rooms. Maha asked Sami to make notes. He began with chairs, then stopped. 'Who uses the rooms?' he asked. 'Different groups,' Imad replied. 'Some sessions last all day.' Sami asked about desk height, room size and delivery access. One room was upstairs. He wrote LIFT in large letters, and Imad laughed. 'I remember.' Maha asked when the centre needed a proposal. Friday, Imad said. Sami checked the supplier's reply time before agreeing. At the end, his page held fewer prices than he expected, and more questions. Imad took a photograph of it. 'Send these to me,' he said. 'I need answers from our management too.'"""),
],
]
for c, additions in zip(book['chapters'], scenes):
    old = c['text']; expanded=[]
    for i, paragraph in enumerate(old):
        expanded.append(paragraph)
        expanded.extend(t for after,t in additions if after == i)
    c['text'] = expanded

new_words = [
 [('district','حي / منطقة داخل المدينة','The office is in a different district.','district يحدد منطقة داخل المدينة؛ address يحدد العنوان.','in a district'),('connection','وصلة انتقال بين خطين','There is a connection between the two lines.','في التنقل: انتقال يربط بين خدمتين أو خطين.','a connection between A and B')],
 [('refundable','قابل للاسترداد','The deposit is refundable under these conditions.','لا تعني استردادًا بلا شروط؛ اقرأ ما يجعل المبلغ قابلًا للاسترداد.','a refundable deposit'),('balance','رصيد / مبلغ متبقٍ','Check your balance before making a payment.','bank balance رصيد الحساب؛ outstanding balance المبلغ الذي لم يُسدّد.','a bank balance / an outstanding balance')],
 [('arrangement','ترتيب متفق عليه','The new arrangement gives each person one evening.','تنظيم عملي متفق عليه، وقد يتغير باتفاق جديد.','make an arrangement'),('availability','الأوقات التي تكون فيها متاحًا / التوافر','Please send your availability for next week.','available صفة؛ availability اسم. في المواعيد: الأوقات المناسبة لك.','confirm your availability')],
 [('requirement','متطلب / احتياج يجب تلبيته','We need to understand each requirement before choosing furniture.','ما يحتاجه الاستخدام فعلًا، وقد يختلف عما أعجب الشخص في الصورة.','meet a requirement'),('appointment','موعد مرتب مع شخص أو جهة','I have an appointment with the manager at two.','موعد متفق عليه؛ يختلف عن deadline، آخر وقت لإنجاز شيء.','make an appointment with someone')],
 [('reschedule','يعيد تحديد الموعد','Could we reschedule the meeting for Thursday?','يغيّر الموعد؛ لا يعني إلغاء الحدث نهائيًا.','reschedule something for a new time'),('update','مستجدات / تحديث','Please give me an update on the delivery.','اسم هنا: أحدث ما وصل إليه الأمر؛ وقد تأتي فعلًا: update the record.','give someone an update on something')],
 [('budget','ميزانية','Our budget includes materials and the room fee.','خطة للمال المتاح واستخدامه؛ estimate تقدير لبند أو نتيجة.','stay within a budget'),('break even','يغطي التكاليف دون ربح أو خسارة','If income equals all costs, we break even.','في الحساب المبسّط هنا: إجمالي الدخل يساوي إجمالي التكاليف؛ لا يكفي تغطية المواد وحدها.','break even / reach break-even')],
 [('approval','موافقة','We need the team’s approval before accepting extra work.','approve فعل، وapproval اسم؛ المقترح لا يصبح موافقًا عليه بمجرد إرساله.','get approval for something'),('risk','مخاطرة / احتمال نتيجة سلبية','Late bookings are a risk to the plan.','احتمال يؤثر سلبًا في الهدف؛ لا يعني أن الضرر وقع بالفعل.','a risk to something')],
 [('invoice','فاتورة تطلب السداد','The invoice shows the fee and the payment date.','invoice مطالبة بالدفع؛ receipt إثبات دفع. لا تفترض السداد لمجرد وجود فاتورة.','issue an invoice / pay an invoice'),('outstanding','غير مسدّد','The outstanding balance is now zero.','في outstanding balance: المتبقي للسداد؛ وللكلمة معنى آخر في سياقات أخرى هو ممتاز.','an outstanding balance')]
]
for c, ws in zip(book['chapters'],new_words):
    c['words'].extend([list(w[:4]) for w in ws])

# Each expression is taught as a usable unit, with a contrast or word family where useful.
patterns = [
 ['reach a destination','on the platform','a landmark in the city','within walking distance of','follow a route','ask for directions','get lost in a city','an advertisement for a room','follow someone / follow instructions','reach a place (without to)'],
 ['pay / return a deposit','pay in advance','the total cost of something','give notice / a notice period','pay monthly rent','a copy of the agreement','can afford something / to do something','in good condition','make a payment','compare travel costs'],
 ['meet / miss a deadline','make / keep a commitment','a reliable person / reliable information','take turns doing something','work a shift','prepare for a meeting / prepare a document','in return for something','income from something','use a room for storage','rely on someone or something'],
 ['available for use / available at a time','a supplier of equipment','confirm a date / confirm that…','put something in writing','be in stock','reserve a delivery slot','a customer needs something','reply to a message','a contact for an order','read the details back to someone'],
 ['evidence of something','a delay in delivery','take responsibility for something','follow up with someone','be out of order','at the loading entrance','on the ground floor','a solution to a problem','check with a colleague','blame someone for something'],
 ['demand for a service','give priority to something','an estimate of costs','feedback on a plan','regular use / a regular user','limited time / limited resources','book a place','subtract direct costs','support a project','clash with another appointment'],
 ['send a proposal','during a trial period','negotiate terms with someone','agree to the terms','an expense / operating expenses','reduce by an amount / reduce to a total','pay a fee','persuade someone to do something','review an agreement','accept an offer'],
 ['get / issue a refund','an alternative to something','an opportunity to do something','keep a promise to someone','cancel a booking','be entitled to something','make a contribution to something','keep a receipt','check the rota','go ahead with a plan']
]
families = {
 'reliable':'rely → reliable: يعتمد ← يمكن الاعتماد عليه',
 'available':'available (صفة) → availability (اسم)',
 'availability':'available (متاح) → availability (التوافر)',
 'confirm':'confirm (يؤكد) → confirmation (تأكيد)',
 'payment':'pay (يدفع) → payment (دفعة / سداد)',
 'refundable':'refund (رد مبلغ) → refundable (قابل للاسترداد)',
 'responsibility':'responsible for (مسؤول عن) → responsibility (مسؤولية)',
 'solution':'solve (يحل) → solution (حل)',
 'proposal':'propose (يقترح) → proposal (مقترح)',
 'approval':'approve (يوافق) → approval (موافقة)',
 'contribution':'contribute (يساهم) → contribution (مساهمة)',
 'requirement':'require (يتطلب) → requirement (متطلب)',
 'estimate':'estimate تأتي اسمًا وفعلًا؛ estimated صفة بمعنى مقدّر',
 'budget':'budget ميزانية؛ ليس مرادفًا لكل تكلفة مفردة',
 'invoice':'invoice: مطالبة بالدفع؛ receipt: إثبات الدفع',
 'receipt':'receipt: إثبات دفع؛ invoice: مطالبة بالدفع',
 'income':'income: دخل؛ expense: مصروف؛ profit: ما يتبقى بعد كل التكاليف',
 'outstanding':'outstanding balance: مبلغ لم يسدد؛ outstanding work: عمل ممتاز',
}
for i,c in enumerate(book['chapters']):
    for j,w in enumerate(c['words']):
        pattern = patterns[i][j] if j < 10 else new_words[i][j-10][4]
        if len(w)<5:w.append([])
        w.append({'pattern':pattern,'family':families.get(w[0],''),'introduced':i})

def block(id,title,form,meaning,examples,error,fix,why):
    return dict(id=id,title=title,form=form,meaning=meaning,examples=examples,error=error,fix=fix,why=why)
grammar = [
 [block('have','Have / Has: لديه','I / you / we / they + have · he / she / it + has','للتعبير عن امتلاك شيء أو وجوده لدى شخص أو مكان.',[['The station has two entrances.','للمحطة مدخلان.'],['We have an address.','لدينا عنوان.']],'The station have two entrances.','The station has two entrances.','The station مفرد ويقابله it، لذلك has.'),
  block('can','Can: القدرة والإمكان','فاعل + can / cannot + فعل أساسي','تأتي صيغة الفعل نفسها مع جميع الضمائر بعد can.',[['You can reach the office on foot.','يمكنك الوصول إلى المكتب مشيًا.'],['She cannot follow this route.','لا تستطيع اتباع هذا المسار.']],'She can reaches the office.','She can reach the office.','لا نضيف s أو to بعد can.'),
  block('comparison','المقارنة بين خيارين','صفة قصيرة + er + than · more / less + صفة أطول + than','نقارن بُعدًا معينًا، مثل السعر أو الوقت؛ الأقل سعرًا ليس دائمًا الأنسب.',[['This route is shorter than the other one.','هذا المسار أقصر من الآخر.'],['This room is less expensive than that one.','هذه الغرفة أقل تكلفة من تلك.']],'This route is more shorter.','This route is shorter.','لا نجمع more و-er في هذه المقارنة.')],
 [block('obligation','Have to / Has to: يلزمه','I / you / we / they have to · he / she / it has to + فعل','التزام أو ضرورة في الموقف. يعود has إلى have بعد does.',[['The tenant has to give notice.','يلزم المستأجر تقديم إشعار.'],['Does she have to pay today?','هل يلزمها الدفع اليوم؟']],'Does she has to pay?','Does she have to pay?','does تحمل علامة المفرد، لذلك نستخدم have بعدها.'),
  block('permission','عدم الإلزام والمنع','do not have to = ليس ضروريًا · must not = ممنوع','الفارق يغيّر المعنى: الفعل الاختياري يختلف عن الفعل الممنوع.',[["You don't have to pay three months.",'لا يلزمك دفع ثلاثة أشهر.'],['You must not block the entrance.','يجب ألا تسد المدخل.']],'You must not pay today. (والمقصود: الدفع اختياري)',"You don't have to pay today.",'must not تفيد المنع، لا مجرد عدم الضرورة.'),
  block('afford','تحمّل التكلفة','can / cannot afford + اسم · can afford to + فعل','afford ترتبط بما تسمح به الموارد؛ لا تعني فقط إعجابك بالخيار.',[['I can afford the deposit.','أستطيع تحمّل التأمين.'],['I cannot afford to pay three months.','لا أستطيع تحمّل دفع ثلاثة أشهر.']],'I cannot to afford this room.','I cannot afford this room.','بعد cannot يأتي afford مباشرة؛ to قد تأتي بعدها إذا تبعها فعل آخر.')],
 [block('requests','Ask / Tell + شخص + To','ask / tell + شخص + to + فعل · not to + فعل للنفي','ask لطلب فعل، وtell لتوجيه الشخص إليه.',[['She asked me to prepare the invitation.','طلبت مني تجهيز الدعوة.'],['He told us not to promise a number.','طلب منا ألا نعد بعدد.']],'She asked me prepare it.','She asked me to prepare it.','نحتاج to قبل الفعل المطلوب.'),
  block('continuous','المضارع المستمر','am / is / are + فعل-ing','ما يجري الآن أو في فترة مؤقتة حول الحاضر.',[['He is working an evening shift this week.','يعمل هذا الأسبوع في وردية مسائية.'],['They are preparing for a meeting.','يستعدون لاجتماع.']],'He working this week.','He is working this week.','تحتاج الصيغة إلى فعل be المناسب، لا ing وحدها.'),
  block('wordform','الصفة والاسم','available: صفة · availability: اسم','نغيّر تركيب الجملة بحسب الوظيفة التي تؤديها الكلمة.',[['I am available on Thursday.','أنا متاح يوم الخميس.'],['Please confirm your availability.','يرجى تأكيد أوقات توافرك.']],'Please send your available.','Please send your availability.','بعد your هنا نحتاج اسمًا، وليس الصفة available.')],
 [block('perfect','المضارع التام','I / you / we / they have + التصريف الثالث · he / she / it has + التصريف الثالث','حدث تم وله صلة بالحالة الآن. have/has هنا فعل مساعد، لا تعني لديه.',[['I have checked the stock.','تحققت من المخزون؛ النتيجة متاحة الآن.'],["She hasn't confirmed the time yet.",'لم تؤكد الوقت حتى الآن.']],'She have confirmed the date.','She has confirmed the date.','She تأخذ has. والتصريف الثالث من confirm هو confirmed.'),
  block('past','الماضي البسيط مع وقت منتهٍ','فعل ماضٍ + yesterday / last week / وقت محدد منتهٍ','عند تحديد زمن منتهٍ مثل yesterday نستخدم الماضي البسيط في هذه الأمثلة.',[['I checked the order yesterday.','راجعت الطلب أمس.'],['We sent the details last week.','أرسلنا التفاصيل الأسبوع الماضي.']],'I have checked it yesterday.','I checked it yesterday.','yesterday وقت منتهٍ محدد، لذلك checked هنا.'),
  block('reply','الفعل وحرف الجر','reply to a message · confirm a date · contact someone','كل فعل له تركيب؛ لا نضيف حرف جر واحدًا لجميع الأفعال.',[['Please reply to my email.','يرجى الرد على بريدي.'],['Please contact the supplier.','يرجى التواصل مع المورد.']],'Please reply my email.','Please reply to my email.','reply تحتاج to قبل الرسالة؛ contact شخصًا مباشرة.')],
 [block('pastcontinuous','الماضي المستمر','I / he / she / it was + ing · you / we / they were + ing','نشاط كان جاريًا عندما وقع حدث آخر.',[['The driver was waiting when I called.','كان السائق ينتظر عندما اتصلت.'],['They were working while I checked the notes.','كانوا يعملون بينما كنت أراجع الملاحظات.']],'They was waiting.','They were waiting.','مع They نستخدم were.'),
  block('prepositions','تراكيب المتابعة والمكان','check with someone · on the ground floor · at an entrance','نثبت حرف الجر مع العبارة في سياق استعمالها.',[['I checked with my colleague.','تحققت بالسؤال لدى زميلي.'],['The room is on the ground floor.','الغرفة في الطابق الأرضي.']],'The room is in the ground floor.','The room is on the ground floor.','في هذا الاستعمال نقول on مع الطابق.'),
  block('reschedule','تغيير الموعد','reschedule + حدث + for + الموعد الجديد','تغيير الموعد مع بقاء الحدث؛ cancel تعني إلغاءه.',[['Could we reschedule the meeting for Thursday?','هل يمكن نقل الاجتماع إلى الخميس؟'],['Please give me an update on the delivery.','يرجى إبلاغي بمستجدات التوصيل.']],'reschedule the meeting at Thursday','reschedule the meeting for Thursday','نستخدم for قبل الموعد الجديد في هذا التركيب.')],
 [block('condition','الشرط والنتيجة','If + مضارع بسيط, will / will not + فعل أساسي','احتمال مستقبلي ترتبط نتيجته بتحقق الشرط.',[['If enough people book, we will run the workshop.','إذا حجز عدد كافٍ فسنقيم الورشة.'],["If the times clash, we won't offer both sessions.",'إذا تعارض الموعدان فلن نقدم الجلستين معًا.']],'If people will book, we will run it.','If people book, we will run it.','في هذا النمط نضع المضارع البسيط بعد if.'),
  block('nounadjective','الصفة قبل الاسم','limited hours · regular users · direct costs','الصفة تصف الاسم. لا نستبدلها بالظرف المنتهي بـ ly في هذه المواضع.',[['We have limited opening hours.','لدينا ساعات فتح محدودة.'],['We asked regular users for feedback.','طلبنا ملاحظات المستخدمين المنتظمين.']],'We need regularly users.','We need regular users.','نحتاج صفة تصف users، وهي regular.'),
  block('finance','تركيب المقارنة المالية','income − direct costs = contribution · income = all costs → break even','حساب مبسّط في القصة: المساهمة بعد المواد ليست بالضرورة ربحًا؛ قد تبقى تكلفة المكان.',[['The contribution helps cover the room fee.','تساعد المساهمة في تغطية مقابل المكان.'],['We break even when income covers all costs exactly.','نتعادل عندما يغطي الدخل جميع التكاليف تمامًا.']],'Income minus materials is always profit.','Income minus materials may still have to cover other costs.','لا نسمي المبلغ ربحًا قبل احتساب كل التكاليف المعنية.')],
 [block('could','الاقتراح والطلب بـ Could','could + فعل أساسي','صياغة مرنة لطلب أو اقتراح؛ تحتاج إلى جواب حتى تصبح اتفاقًا.',[['Could we review the terms?','هل يمكن مراجعة الشروط؟'],['We could share the cleaning tasks.','يمكننا اقتسام مهام التنظيف.']],'We could to reduce the fee.','We could reduce the fee.','بعد could يأتي الفعل الأساسي دون to.'),
  block('infinitive','Persuade / Offer','persuade + شخص + to + فعل · offer to + فعل','إقناع شخص بفعل شيء، أو عرض القيام بفعل.',[['She persuaded him to read the proposal.','أقنعته بقراءة المقترح.'],['They offered to reduce the fee.','عرضوا تخفيض المقابل.']],'She persuaded him read it.','She persuaded him to read it.','نحتاج to بين الشخص والفعل.'),
  block('byto','By / To في الأرقام','reduce by = مقدار التخفيض · reduce to = القيمة النهائية','من 1,200 إلى 1,000: التخفيض by 200، والقيمة الجديدة to 1,000.',[['They reduced the fee by 200.','خفضوا المقابل بمقدار 200.'],['They reduced the fee to 1,000.','خفضوا المقابل إلى 1,000.']],'The fee fell by 1,000. (من 1,200 إلى 1,000)','The fee fell by 200, to 1,000.','by تحدد الفرق، وto تحدد الناتج.'),
  block('tags','سؤال التأكيد','We are…, aren’t we? · You have…, don’t you?','عبارة قصيرة تطلب التأكيد. يتغير فعلها بحسب تركيب الجملة.',[["We are doing the cleaning, aren't we?",'نحن نتولى التنظيف، أليس كذلك؟'],["You have an address, don't you?",'لديك عنوان، أليس كذلك؟']],'We are doing the cleaning, don’t we?',"We are doing the cleaning, aren't we?",'مع are نستخدم aren’t في سؤال التأكيد؛ المثال هنا موجب ثم سؤال منفي.')],
 [block('will','Will / Won’t','كل الضمائر + will / will not + فعل أساسي','قرار أو وعد أو نتيجة مستقبلية بحسب السياق. نحدد المهمة والموعد.',[['I will send the proposal by Friday.','سأرسل المقترح بحلول الجمعة.'],["She won't confirm before checking.",'لن تؤكد قبل التحقق.']],'She will sends the invoice.','She will send the invoice.','لا نضيف s بعد will حتى مع she.'),
  block('entitlement','Be entitled to','am / is / are entitled to + اسم','التعبير عن الاستحقاق. في القصة يستند إلى شروط الحجز المحددة.',[['They are entitled to a refund under these terms.','يحق لهم استرداد المبلغ بموجب هذه الشروط.'],['She is entitled to a refund.','يحق لها استرداد المبلغ.']],'They entitled for a refund.','They are entitled to a refund.','نحتاج فعل be وحرف الجر to.'),
  block('documents','Invoice / Receipt / Outstanding','invoice → amount due · receipt → payment recorded · outstanding balance → unpaid amount','نقرأ نوع المستند وحالة المبلغ بدل افتراض أن كل ورقة تعني السداد.',[['The invoice shows 1,000 due.','توضح الفاتورة مبلغًا مستحقًا قدره 1,000.'],['After payment, the outstanding balance is zero.','بعد السداد يصبح المتبقي غير المسدد صفرًا.']],'An invoice always proves payment.','A receipt records payment.','الفاتورة قد تصدر قبل الدفع؛ الإيصال هو إثبات الدفع هنا.')]
]
outcomes = [
 ['تطلب اتجاهًا وتحدد وجهة ومسارًا.','تستخدم have وhas وcan، وتقارن خيارين.'],
 ['تقارن التكلفة الكلية والدفعة الأولى.','تميّز بين الالتزام وعدم الضرورة والمنع.'],
 ['تحدد أوقات توافرك وتطلب مهمة من شخص.','تحوّل available إلى availability داخل جملة صحيحة.'],
 ['تصف حالة طلب وتطلب تأكيدًا مكتوبًا.','تميّز have/has المساعدة من معنى الامتلاك.'],
 ['تصوغ تحديثًا وتطلب تغيير موعد.','تصف ما كان جاريًا حين وقع حدث آخر.'],
 ['تطلب ملاحظات وتقرأ ميزانية مبسّطة.','تربط شرطًا بنتيجة، وتميّز المساهمة من الربح.'],
 ['تقترح وتتفاوض وتطلب موافقة.','تفرق بين مقدار التخفيض والقيمة النهائية.'],
 ['تحدد التزامًا وموعدًا واستحقاقًا.','تفرق بين الفاتورة والإيصال والمبلغ غير المسدد.']
]
for i,c in enumerate(book['chapters']):
    c['grammar']['blocks']=grammar[i]
    c['outcomes']=outcomes[i]

book['id']='riyadh-foundation-v4'
book['curriculum']={
 'edition':'foundation-2026-12-28',
 'level':2,
 'cycle':['اقرأ','استخرج','ركّب','اختبر','راجع'],
 'references':[
  ['Oxford Bookworms: المستوى والتدرّج','https://www.oup.es/oxfordbookwormslibrary/'],
  ['Oxford: متوسط طول المستوى الثاني','https://www.oupjapan.co.jp/en/gradedreaders/bookworms.shtml?language=en'],
  ['Oxford: عينة رسمية وبنية الكتاب وسلّم التراكيب','https://online.oupe.es/ELT/documents/Shakespearecompetition/bookworms-2-much-ado-about-nothing-sample-act.pdf']
 ],
 'note':'الرياض نص أصلي. المستوى الثاني مرجع للتدرّج، وليس اعتمادًا من أكسفورد أو مطابقة مدققة لقائمتها المعجمية. London وLove Story غير مضافين.'
}

# Exercise metadata links feedback and later review to the exact learning target.
old_targets = [
 [['reach'],[],[],[],['destination'],['route'],['get lost'],['landmark'],['within walking distance'],[]],
 [[],[],['afford'],['agreement'],['deposit'],['total cost'],['notice period'],['condition'],['in advance'],['agreement']],
 [['take turns'],['prepare'],['rely on'],['shift'],['reliable'],['deadline'],['income'],['storage'],['take turns'],['commitment']],
 [['confirm'],['reply'],['in stock'],[],['supplier'],['delivery slot'],['confirm'],['contact'],['in writing'],['in stock','available']],
 [[],[],['check with'],['ground floor'],['out of order'],['evidence'],['solution'],['loading entrance'],['follow up'],['responsibility']],
 [['go ahead'],['clash'],['limited'],['clash'],['priority'],['estimate'],['book'],['regular'],['demand'],['direct costs']],
 [['review'],['persuade'],['reduce'],['reduce'],['proposal'],['trial period'],['negotiate'],['expense'],['accept','terms'],['reduce','fee']],
 [['receipt'],['entitled to'],['go ahead'],['cancel'],['refund'],['receipt'],['rota'],['opportunity'],['keep a promise'],['alternative']]
]
ruleids = [
 ['can','comparison','have','continuous'],
 ['obligation','obligation','afford','prepositions'],
 ['requests','requests','prepositions','continuous'],
 ['perfect','reply','have','past'],
 ['pastcontinuous','pastcontinuous','prepositions','prepositions'],
 ['condition','condition','nounadjective','have'],
 ['could','infinitive','infinitive','byto'],
 ['will','entitlement','past','perfect']
]
for i,c in enumerate(book['chapters']):
    for j,q in enumerate(c['questions']):
        q.append({'targets':['word:'+x for x in old_targets[i][j]],'rule':ruleids[i][j] if j<4 else None,'origin':i})

# Each row: a genuinely usable context, answer, plausible alternatives, focal target.
extra_checks = [
 [
 ('The train leaves from ___ 3.','platform',['district','landmark','advertisement'],'platform'),
 ('We asked a local resident for ___ to the office.','directions',['payments','expenses','receipts'],'directions'),
 ('The room ___ includes a telephone number.','advertisement',['commitment','balance','invoice'],'advertisement'),
 ('Please ___ the signs to the exit.','follow',['afford','refund','negotiate'],'follow'),
 ('Can we ___ the station before six?','reach',['confirm','cancel','reduce'],'reach'),
 ('The office is in a different ___ of the city.','district',['deposit','deadline','invoice'],'district'),
 ('Check the ___ between the two train lines.','connection',['contribution','condition','commitment'],'connection'),
 ('Choose the correct question.','Does the office have two entrances?',['Does the office has two entrances?','Do the office has two entrances?','Does the office having two entrances?'],'have')],
 [
 ('The ___ is 1,800, but the deposit is separate.','monthly rent',['notice period','travel time','contact name'],'monthly rent'),
 ('We cannot ___ to pay the full amount today.','afford',['confirm','reach','follow'],'afford'),
 ('Please make the first ___ before moving in.','payment',['platform','proposal','priority'],'payment'),
 ('The room is cheaper, but daily bus fares increase the ___.','travel costs',['room size','notice period','bank balance'],'travel costs'),
 ('The deposit can be returned under the agreed terms. It is ___.','refundable',['outstanding','limited','regular'],'refundable'),
 ('After the payment, the bank ___ was 900.','balance',['invoice','appointment','platform'],'balance'),
 ('Paying today is optional. Choose the accurate sentence.',"You don't have to pay today.",['You must not pay today.','You have to pay today.','You cannot pay today.'],'permission'),
 ('The nearer room saves money on journeys. We compare rent and ___.','travel costs',['room colour','family names','book covers'],'travel costs')],
 [
 ('My evening ___ ends at nine.','shift',['receipt','deposit','district'],'shift'),
 ('Please ___ for the interview before Friday.','prepare',['cancel','refund','afford'],'prepare'),
 ('They repaired books ___ for use of the room.','in return',['in stock','out of order','within walking distance'],'in return'),
 ('Can we ___ this timetable, or is it likely to change?','rely on',['reply to','blame for','reschedule for'],'rely on'),
 ('Our new ___ gives each person one evening.','arrangement',['advertisement','evidence','destination'],'arrangement'),
 ('Please send your ___ for next week.','availability',['available','availably','avail'],'availability'),
 ('The supplier has not confirmed the time. Is it sensible to ___ it?','rely on',['pay in advance for','get lost in','take turns on'],'rely on'),
 ('The teacher asked us ___ during the quiet session.','not to talk',['to not talking','not talk','not to talking'],'requests')],
 [
 ('The office is ___ for meetings after four.','available',['refundable','outstanding','monthly'],'available'),
 ('A ___ needs twelve desks for a training room.','customer',['deposit','district','receipt'],'customer'),
 ('I will ___ to your message before noon.','reply',['reach','afford','reduce'],'reply'),
 ('Please ___ the address so I can check what you heard.','read back',['break even','go ahead','take turns'],'read back'),
 ('A desk must fit the user. That is a ___.','requirement',['refund','rota','district'],'requirement'),
 ('I have an ___ with the manager at ten.','appointment',['expense','estimate','entrance'],'appointment'),
 ('Choose the sentence about a completed action with a result now.','She has checked the stock.',['She have checked the stock.','She has check the stock.','She checking the stock.'],'perfect'),
 ('They need written confirmation. Please put the date ___.','in writing',['in stock','in return','out of order'],'in writing')],
 [
 ('Heavy traffic caused a ___ in delivery.','delay',['deposit','demand','district'],'delay'),
 ('There are no stairs to climb: the room is on the ___.','ground floor',['notice period','trial period','delivery slot'],'ground floor'),
 ('Before answering, I will ___ the building manager.','check with',['follow to','rely at','reply from'],'check with'),
 ('Check the facts before you ___ the driver.','blame',['book','afford','reach'],'blame'),
 ('Tuesday no longer works. Could we ___ the meeting for Thursday?','reschedule',['refund','store','reduce'],'reschedule'),
 ('Please give me an ___ on the order by three.','update',['expense','agreement','advertisement'],'update'),
 ('Choose the sentence describing an action in progress in the past.','They were waiting when I called.',['They was waiting when I called.','They were wait when I called.','They waiting when I called.'],'pastcontinuous'),
 ('The appointment time has changed. Please send the new details ___.','in writing',['in stock','in return','out of order'],'in writing')],
 [
 ('We changed the poster after getting ___ from users.','feedback',['storage','deposit','income'],'feedback'),
 ('There are only two free evenings. Our time is ___.','limited',['refundable','outstanding','reliable'],'limited'),
 ('Workshop income helps ___ the free study space.','support',['blame','cancel','reschedule'],'support'),
 ('Both sessions start at seven, so they ___.','clash',['refund','reach','reply'],'clash'),
 ('We planned how to use the available money in our ___.','budget',['landmark','platform','receipt'],'budget'),
 ('Income is 1,000 and all costs are 1,000. We ___.','break even',['make a profit of 1,000','lose 1,000','have no expenses'],'break even'),
 ('We need at least eight bookings. If eight people ___, we will run the session.','book',['will book','booking','has booked'],'condition'),
 ('The budget says 1,200; the actual total is 1,000. Before accepting it, ___ the difference.','review',['refund','follow','reach'],'review')],
 [
 ('The organisation charges a monthly ___ for use of the room.','fee',['route','reply','platform'],'fee'),
 ('Clear evidence may ___ the manager to accept the plan.','persuade',['afford','reschedule','return'],'persuade'),
 ('We will ___ the arrangement after eight weeks.','review',['refund','reach','blame'],'review'),
 ('Please read the conditions before you ___ the offer.','accept',['clash','afford','follow up'],'accept'),
 ('The manager has not agreed yet. We are waiting for ___.','approval',['availability','storage','income'],'approval'),
 ('Low attendance is a ___ to the budget, so we prepared a smaller plan.','risk',['receipt','refund','route'],'risk'),
 ('The fee fell from 1,200 to 1,000. It was reduced ___ 1,000.','to',['by','at','with'],'byto'),
 ("Complete: We are sharing the work, ___?","aren't we",["don't we","isn't it","hasn't she"],'tags')],
 [
 ('Please ___ my booking; I can no longer attend.','cancel',['confirm','support','reach'],'cancel'),
 ('Under these booking terms, early cancellations are ___ a refund.','entitled to',['available at','responsible of','limited by'],'entitled to'),
 ('After materials, the workshop made a ___ of 400 towards the room fee.','contribution',['destination','connection','condition'],'contribution'),
 ('Eight people can still attend, so the workshop will ___.','go ahead',['get lost','break a promise','take turns'],'go ahead'),
 ('Before payment, the supplier issued an ___ showing the amount due.','invoice',['receipt','advertisement','appointment'],'invoice'),
 ('The amount not yet paid is the ___ balance.','outstanding',['refundable','regular','available'],'outstanding'),
 ('You cannot attend at three. Ask for another option.','Could you suggest an alternative time?',['I confirm three without checking.','The invoice is proof that three is paid.','I will be at three although I cannot attend.'],'alternative'),
 ('We have received payment. Which document records it?','a receipt',['an unpaid invoice','a proposal','an advertisement'],'receipt')],
]
serial=0
def question(kind,prompt,answer,wrong,why,targets=(),rule=None,tiles=False):
    global serial
    pos=serial%4;serial+=1
    options=list(wrong);options.insert(pos,answer)
    meta={'targets':['word:'+x for x in targets],'rule':rule}
    if tiles:
        tokens=answer.split(' ')
        # Stable scramble, with independent indices even when a word repeats.
        indices=list(range(len(tokens))); indices=indices[::2][::-1]+indices[1::2]
        meta.update(mode='tiles',tiles=[tokens[k] for k in indices])
    return [kind,prompt,options,pos,why,meta]

tile_tasks=[
 [('رتّب جملة: للمكتب مدخلان.','The office has two entrances.','have'),('رتّب جملة: يمكنك الوصول إلى المحطة مشيًا.','You can reach the station on foot.','can')],
 [('رتّب سؤالًا: هل يلزمها الدفع اليوم؟','Does she have to pay today?','obligation'),('رتّب جملة: لا يلزمنا الدفع مقدمًا.','We do not have to pay in advance.','permission')],
 [('رتّب جملة: طلبت مني تأكيد أوقات توافري.','She asked me to confirm my availability.','requests'),('رتّب جملة: يعمل هذا الأسبوع في وردية مسائية.','He is working an evening shift this week.','continuous')],
 [('رتّب جملة: أكدت المورّدة موعد التوصيل.','The supplier has confirmed the delivery slot.','perfect'),('رتّب طلبًا: يرجى الرد على بريدي.','Please reply to my email.','reply')],
 [('رتّب جملة: كانوا ينتظرون عندما اتصلت.','They were waiting when I called.','pastcontinuous'),('رتّب طلبًا: هل يمكن نقل الاجتماع إلى الخميس؟','Could we reschedule the meeting for Thursday?','reschedule')],
 [('رتّب جملة: إذا حجز الناس فسنقيم الورشة.','If people book, we will run the workshop.','condition'),('رتّب جملة: طلبنا ملاحظات المستخدمين المنتظمين.','We asked regular users for feedback.','nounadjective')],
 [('رتّب اقتراحًا: يمكننا مراجعة شروط الدفع.','We could review the payment terms.','could'),('رتّب جملة: خفضوا المقابل إلى 1,000.','They reduced the fee to 1,000.','byto')],
 [('رتّب وعدًا محددًا: سأرسل الفاتورة بحلول الجمعة.','I will send the invoice by Friday.','will'),('رتّب جملة: يحق لهم استرداد المبلغ.','They are entitled to a refund.','entitlement')]
]
for i,c in enumerate(book['chapters']):
    rule_lookup={g['id']:g for g in grammar[i]}
    for j,(prompt,answer,wrong,target) in enumerate(extra_checks[i]):
        isrule=target in rule_lookup
        why=(rule_lookup[target]['why'] if isrule else next((w[3] for ch in book['chapters'] for w in ch['words'] if w[0]==target),'راجع تركيب العبارة في السياق.'))
        c['questions'].append(question('قواعد' if isrule else 'مفردات',prompt,answer,wrong,why,[] if isrule else [target],target if isrule else None))
    for prompt,answer,rule in tile_tasks[i]:
        g=rule_lookup[rule]
        c['questions'].append(question('تركيب',prompt,answer,['صياغة غير صحيحة','ترتيب يحتاج تصحيحًا','تركيب آخر'],'التركيب: '+g['form']+' — '+g['meaning'],[],rule,tiles=True))

# Add unseen transfer contexts to the comprehensive session.
transfer=[
 ('The meeting has moved to Monday. Please ___ the appointment.','reschedule',['refund','afford','reach'],'reschedule'),
 ('We need a ___ showing the agreed amount before we make the payment.','invoice',['receipt of payment','rota','route'],'invoice'),
 ('The bill was 900 and we paid 600. The outstanding balance is ___.','300',['600','900','1,500'],'outstanding'),
 ('We received 800 and all costs were 800. We ___.','broke even',['made a profit of 800','lost 800','had no costs'],'break even'),
 ('The manager has not signed off the proposal. We still need ___.','approval',['a destination','a receipt','storage'],'approval'),
 ('Choose the accurate phrase after a 100 reduction from 700.','reduced by 100, to 600',['reduced by 600, to 100','reduced by 700, to 600','reduced to 100, by 600'],'reduce'),
 ('Please confirm your ___ for a call between two and four.','availability',['available','availably','avail'],'availability'),
 ('Before choosing a desk, check the user’s ___.','requirements',['refunds','receipts','platforms'],'requirement'),
 ('رتّب سؤالًا: هل يلزم الفريق تأكيد الموعد؟','Does the team have to confirm the date?',['غير صحيح','ترتيب آخر','غير مكتمل'],'obligation'),
 ('رتّب جملة: إذا تعارض الموعدان فسنغير الخطة.','If the times clash, we will change the plan.',['غير صحيح','ترتيب آخر','غير مكتمل'],'condition'),
 ('رتّب جملة: كانت المديرة تتحدث عندما وصلت.','The manager was speaking when I arrived.',['غير صحيح','ترتيب آخر','غير مكتمل'],'pastcontinuous'),
 ('رتّب جملة: أكدت المديرة شروط الدفع.','The manager has confirmed the payment terms.',['غير صحيح','ترتيب آخر','غير مكتمل'],'perfect')
]
for j,(prompt,answer,wrong,target) in enumerate(transfer):
    word=next((w for c in book['chapters'] for w in c['words'] if w[0]==target),None)
    g=next((g for gs in grammar for g in gs if g['id']==target),None)
    final.append(question('تركيب' if j>=8 else 'مفردات',prompt,answer,wrong,(word[3] if word else 'التركيب: '+g['form']+' — '+g['meaning']),[target] if word else [],g['id'] if g and not word else None,tiles=j>=8))
for q in final:
    if len(q)<6:q.append({'targets':[],'rule':None})

# Retrieval in a later chapter uses a different situation from first exposure.
spiral=[
 (1,17,'A visitor asks how to get to your office. Give clear ___.','directions',['payments','receipts','expenses'],'directions'),
 (2,16,'The owner returns the security money under the agreement. This money is the ___.','deposit',['monthly income','travel cost','notice period'],'deposit'),
 (2,17,'The training room is close enough to reach on foot. It is ___.','within walking distance',['out of order','in advance','in stock'],'within walking distance'),
 (3,16,'You agree to call by noon. Calling by noon is your ___.','commitment',['destination','condition of the room','bank balance'],'commitment'),
 (3,17,'Your manager needs the figures before Friday. Friday is the ___.','deadline',['deposit','platform','income'],'deadline'),
 (4,16,'The company providing replacement desks is the ___.','supplier',['tenant','passenger','landmark'],'supplier'),
 (5,16,'Two sessions clash. We need to ___ one of them for another evening.','reschedule',['refund','afford','blame'],'reschedule'),
 (5,17,'Before treating the expected bookings as real demand, ask for ___.','evidence',['a destination','a deposit receipt','a platform number'],'evidence'),
 (6,16,'Before accepting a monthly fee, compare it with the money in your ___.','budget',['route','receipt','appointment'],'budget'),
 (7,16,'The team has not agreed to the extra task. Get their ___ before promising it.','approval',['advertisement','income','destination'],'approval'),
 (7,17,'The client needs a written plan with prices and dates. Send a ___.','proposal',['refund','receipt','rota'],'proposal'),
]
for i,j,prompt,answer,wrong,target in spiral:
    w=next(w for c in book['chapters'] for w in c['words'] if w[0]==target)
    q=question('مفردات',prompt,answer,wrong,w[3],[target])
    q[5]['revisitFrom']=w[5]['introduced']
    book['chapters'][i]['questions'][j]=q

# Explicit links for all 25 taught structures, including lexical grammar.
book['chapters'][2]['questions'][15][5]['rule']='wordform'
book['chapters'][5]['questions'][15][5]['rule']='finance'
book['chapters'][7]['questions'][14][5]['rule']='documents'
book['chapters'][2]['questions'][0][5]['rule']=None
book['chapters'][3]['questions'][2][5]['rule']=None
book['chapters'][5]['questions'][3][5]['rule']=None
# Replace implausible distractors with common language confusions.
fixes={
 (0,2):['have','are','having'],
 (1,3):['a copy for the agreement','a copy to the agreement','a copy at the agreement'],
 (2,4):['reliant','available','regular'],
 (3,6):['confirmed','confirmation','confirming'],
 (4,2):['to','at','for'],
 (4,3):['in','at','by'],
 (4,5):['an estimate','a proposal','an invitation'],
 (4,6):['solve','solved','solving'],
 (4,9):['She took responsible for the task.','She took responsibly for the task.','She took responsibility to the task.'],
 (5,1):['are','were','have'],
 (5,2):['limit','limitation','limiting'],
 (5,5):['estimated','estimating','estimates'],
 (5,7):['regularly','regularity','regulate'],
 (5,8):['There is demand of evening sessions.','There is demand on evening sessions.','There is demand with evening sessions.'],
 (5,9):['directly costs','direct costly','directly cost'],
 (6,2):['for','at','by'],
 (6,4):['propose','proposing','proposed'],
}
for (i,j),wrong in fixes.items():
    q=book['chapters'][i]['questions'][j]
    correct=q[2][q[3]]
    q[2]=wrong.copy();q[2].insert(q[3],correct)
book['chapters'][4]['questions'][5][1]='Information that supports a conclusion is called ___.'

# Editorial pass: keep the scene ahead of its lesson and leave Sami's origin unspecified.
edits = {
 (0, 0): ("Outside the station, he discovered that a line on a small screen could be a very long road.", "Outside the station, he walked to the first corner, stopped, and turned his phone the other way up. On the train, the blue line on the screen looked much shorter."),
 (0, 5): ("He was collecting pictures when he needed an address.", "His sister sent a second message: 'The tower doesn't have a spare bed, does it?' He laughed and opened the room advertisements again."),
 (1, 4): ("He could understand a friendly smile, but he could not keep one as a record.", "Noura signed beside the mark on the wall. 'Now neither of us has to remember whose crack it was,' she said. Sami laughed and saved a photograph of the page."),
 (1, 9): ("He wondered how many people arrived in the city believing that speed was the same as progress.", "A family walked past him. A child ran ahead, then came back for her grandfather's hand. Sami stayed on the bench until the shadow reached his shoes."),
 (3, 10): ("The city had begun to join people together in ways his map could not show.", "Sami opened the message again to check the surname. Then he sent Murad a photograph of the order. 'I think we are working together tomorrow.' The reply came at once: 'You found another route to my chair.'"),
 (4, 7): ("An order marked complete was not yet a customer he understood.", "He typed 'Call Imad after the first session' in his calendar, then added a question: 'Did the smaller room work for you?'"),
 (6, 10): ("For once, she did not argue.", "She picked up the pen. 'Then you can help me check the next week's rota.' She moved the folder away from his elbow and made space for the page."),
}
for (ci,pi),(old,new) in edits.items():
    # Paragraph positions can change during editorial work; match the actual sentence.
    matches=[j for j,t in enumerate(book['chapters'][ci]['text']) if old in t]
    assert len(matches)==1,old
    j=matches[0]
    book['chapters'][ci]['text'][j]=book['chapters'][ci]['text'][j].replace(old,new)

# A small disagreement has a cost before it is resolved; nobody is an effortless helper.
c=book['chapters'][3]
for j,t in enumerate(c['text']):
    if 'she replied with a photograph of the first poster' in t:
        c['text'][j]=t.replace('She had started without waiting for him.', "Across the top it said: OPEN EVERY EVENING. Sami called her. 'We only agreed to three.' 'You said you would help.' 'On Thursday. I said Thursday.' Neither spoke for a moment. Then Dima opened the file again. 'I wanted it to look like a real place,' she said. 'It is a real place,' Sami replied. 'It just closes sometimes.' She changed the line while he stayed on the call.")

english_rules={
 'have':'Have and Has','can':'Can and Cannot','comparison':'Comparing Options',
 'obligation':'Have to and Has to','permission':'Optional or Not Allowed?',
 'afford':'Can Afford','requests':'Ask and Tell Someone to',
 'continuous':'Present Continuous','wordform':'Adjective or Noun?',
 'perfect':'Present Perfect','past':'Past Simple','reply':'Verbs and Prepositions',
 'pastcontinuous':'Past Continuous','prepositions':'Useful Prepositions',
 'reschedule':'Rescheduling','condition':'If and Will','nounadjective':'Adjectives Before Nouns',
 'finance':'Income, Costs and Contribution','could':'Requests with Could',
 'infinitive':'Persuade and Offer','byto':'Reduce By or Reduce To?',
 'tags':'Checking with Tag Questions','will':'Will and Will Not',
 'entitlement':'Be Entitled To','documents':'Invoice, Receipt and Balance'
}
for c in book['chapters']:
    for g in c['grammar']['blocks']:g['labelEn']=english_rules[g['id']]
book['title']='A Place to Begin'
book['ar']='مكان للبداية'
book['id']='a-place-to-begin'
book['place']='Riyadh'
book['curriculum']['note']=book['curriculum']['note'].replace('الرياض نص أصلي.', 'A Place to Begin قصة أصلية تدور في الرياض.')
book['curriculum']['cycle']=['Read','Explore','Build','Practise','Review']

from riyadh_story import apply_story
apply_story(book)
from story_focus import apply_focus
apply_focus(book,final)
from practice_layer import apply_practice
apply_practice(book,final)
from meaning_contrasts import add_contrasts
add_contrasts(book)

# Carry the earlier focal vocabulary into the reader, not only the earlier chapter tab.
all_words=[w for c in book['chapters'] for w in c['words']]
for c in book['chapters']:
    c['wordTotal']=len(re.findall(r"\b[\w]+(?:[’'-][\w]+)*\b",' '.join(c['text'])))
    for w in c['words']:
        variants=[w[0]]+(w[4] if isinstance(w[4],list) else [])
        w[5]['encounters']=[i for i,ch in enumerate(book['chapters']) if any(re.search(r'\b'+re.escape(v)+r'\b',' '.join(ch['text']),re.I) for v in variants)]
book['curriculum']['storyWords']=sum(c['wordTotal'] for c in book['chapters'])
book['curriculum']['focalTerms']=len(all_words)
book['curriculum']['exercises']=sum(len(c['questions']) for c in book['chapters'])+len(final)
folder=p/'books'/'a-place-to-begin'
folder.mkdir(parents=True,exist_ok=True)
edition={'id':'a-place-to-begin','number':1,'level':2,'place':'Riyadh','cover':None,'book':book,'finalQuestions':final}
(folder/'book.json').write_text(json.dumps(edition,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(book['curriculum'],ensure_ascii=False,indent=2))
