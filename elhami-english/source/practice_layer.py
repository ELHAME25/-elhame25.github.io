"""Contextual meaning and productive practice. Existing question IDs stay stable."""
import random

SENTENCES = [
[
('The ticket has our destination on it.','التذكرة تحمل وجهتنا عليها.'),
('This platform has signs for both directions.','هذا الرصيف فيه لوحات للاتجاهين.'),
('We have a famous landmark on our route.','يوجد معلم مشهور على مسارنا.'),
('We have an office within walking distance.','لدينا مكتب على مسافة يمكن قطعها مشيًا.'),
('This route has a connection to the district.','هذا المسار فيه وصلة انتقال إلى الحي.'),
('They have clear directions to the station.','لديهم إرشادات واضحة إلى المحطة.'),
('We have a map so we do not get lost.','لدينا خريطة لكيلا نضل الطريق.'),
('The advertisement has a clear address.','الإعلان يحتوي على عنوان واضح.'),
('We have a clear route to follow.','لدينا مسار واضح لنتبعه.'),
('We have enough time to reach the office.','لدينا وقت كافٍ للوصول إلى المكتب.'),
('This district has two stations.','هذا الحي فيه محطتان.'),
('We have a connection between the two lines.','لدينا وصلة انتقال بين الخطين.')
],[
('We have to pay a refundable deposit.','علينا دفع مبلغ تأمين قابل للاسترداد.'),
('You have to pay the rent in advance.','عليك دفع الإيجار مقدمًا.'),
('We have to compare the total cost.','علينا مقارنة التكلفة الإجمالية.'),
('The tenant has to check the notice period.','على المستأجر التحقق من مدة الإشعار.'),
('She has to pay the monthly rent.','عليها دفع الإيجار الشهري.'),
('We have to read the agreement carefully.','علينا قراءة الاتفاق بعناية.'),
('Do we have to choose a room we cannot afford?','هل علينا اختيار غرفة لا نستطيع تحمل تكلفتها؟'),
('You have to check the condition of the room.','عليك التحقق من حالة الغرفة.'),
('He has to make the first payment today.','عليه سداد الدفعة الأولى اليوم.'),
('We have to include travel costs.','علينا تضمين تكاليف التنقل.'),
('We have to ask whether the deposit is refundable.','علينا السؤال عما إذا كان مبلغ التأمين قابلًا للاسترداد.'),
('You have to check your balance before paying.','عليك التحقق من رصيدك قبل السداد.')
],[
('She asked us to confirm the deadline.','طلبت منا تأكيد الموعد النهائي.'),
('They asked me to keep my commitment.','طلبوا مني الوفاء بالتزامي.'),
('We asked him to find a reliable supplier.','طلبنا منه إيجاد مورّد يمكن الاعتماد عليه.'),
('She asked us to take turns.','طلبت منا أن نتناوب.'),
('He asked me to cover his shift.','طلب مني تغطية ورديته.'),
('They asked us to prepare the room.','طلبوا منا تجهيز الغرفة.'),
('She asked us to help in return.','طلبت منا المساعدة في المقابل.'),
('He asked me to estimate the income.','طلب مني تقدير الدخل.'),
('They asked us to arrange the storage.','طلبوا منا ترتيب مساحة التخزين.'),
('She asked me to rely on confirmed information.','طلبت مني الاعتماد على معلومات مؤكدة.'),
('We asked him to confirm the arrangement.','طلبنا منه تأكيد الترتيب المتفق عليه.'),
('They asked me to send my availability.','طلبوا مني إرسال الأوقات التي أكون فيها متاحًا.')
],[
('We have checked which chairs are available.','تحققنا من الكراسي المتاحة.'),
('The supplier has confirmed the delivery slot.','أكد المورّد الفترة المحددة للتوصيل.'),
('We have called to confirm the appointment.','اتصلنا لتأكيد الموعد.'),
('The customer has sent the details in writing.','أرسل العميل التفاصيل كتابةً.'),
('I have checked which items are in stock.','تحققت من الأصناف المتوافرة في المخزون.'),
('We have booked a delivery slot.','حجزنا فترة محددة للتوصيل.'),
('The customer has asked for a written reply.','طلب العميل ردًا مكتوبًا.'),
('We have received a reply from the supplier.','تلقينا ردًا من المورّد.'),
('She has sent the contact details.','أرسلت بيانات التواصل.'),
('They have asked me to read back the address.','طلبوا مني إعادة قراءة العنوان للتأكيد.'),
('We have checked every requirement.','تحققنا من كل متطلب.'),
('He has confirmed the appointment in writing.','أكد الموعد كتابةً.')
],[
('We were checking the evidence when you called.','كنا نتحقق من الدليل عندما اتصلت.'),
('They were explaining the delay when I arrived.','كانوا يوضحون سبب التأخير عندما وصلت.'),
('We were discussing responsibility when the driver called.','كنا نناقش المسؤولية عندما اتصل السائق.'),
('She was trying to follow up on the delivery.','كانت تحاول متابعة التوصيل.'),
('The lift was out of order.','كان المصعد متعطلًا.'),
('He was waiting at the loading entrance.','كان ينتظر عند مدخل التحميل.'),
('They were waiting on the ground floor.','كانوا ينتظرون في الطابق الأرضي.'),
('We were looking for a practical solution.','كنا نبحث عن حل عملي.'),
('She was calling to check with the supplier.','كانت تتصل للتحقق لدى المورّد.'),
('We were checking the facts before assigning blame.','كنا نتحقق من الحقائق قبل إلقاء اللوم.'),
('He was calling to reschedule the appointment.','كان يتصل لإعادة تحديد الموعد.'),
('They were preparing an update when we arrived.','كانوا يجهزون تحديثًا بالمستجدات عندما وصلنا.')
],[
('We could check demand before booking the room.','يمكننا التحقق من الطلب قبل حجز الغرفة.'),
('We could make evening classes our priority.','يمكننا جعل الحصص المسائية أولويتنا.'),
('She could prepare an estimate of direct costs.','يمكنها إعداد تقدير تقريبي للتكاليف المباشرة.'),
('We could use feedback to improve the workshop.','يمكننا استخدام الملاحظات لتحسين الورشة.'),
('We could offer regular evening sessions.','يمكننا تقديم جلسات مسائية منتظمة.'),
('We could explain that places are limited.','يمكننا توضيح أن الأماكن محدودة.'),
('They could book their places in advance.','يمكنهم حجز أماكنهم مقدمًا.'),
('We could reduce direct costs.','يمكننا خفض التكاليف المباشرة.'),
('The workshop could support the study space.','يمكن للورشة دعم مساحة الدراسة.'),
('We could move sessions that clash.','يمكننا تغيير مواعيد الجلسات التي تتعارض.'),
('We could include materials in the budget.','يمكننا تضمين المواد في الميزانية.'),
('We could break even with ten bookings.','يمكننا تغطية التكاليف دون ربح أو خسارة بعشرة حجوزات.')
],[
('We could review the proposal before accepting it.','يمكننا مراجعة المقترح قبل قبوله.'),
('We have agreed to a trial period.','اتفقنا على فترة تجربة.'),
('We could negotiate a lower monthly fee.','يمكننا التفاوض على مقابل شهري أقل.'),
('We have put the terms in writing.','وضعنا شروط الاتفاق كتابةً.'),
('They have reduced this expense by two hundred.','خفضوا هذه النفقة بمقدار مئتين.'),
('We could reduce the fee by two hundred.','يمكننا خفض المقابل بمقدار مئتين.'),
('The fee has fallen to one thousand.','انخفض المقابل إلى ألف.'),
('We could persuade the owner with clear figures.','يمكننا إقناع المالك بأرقام واضحة.'),
('She asked us to review the agreement.','طلبت منا مراجعة الاتفاق.'),
('We have to read the terms before we accept.','علينا قراءة الشروط قبل أن نقبل.'),
('We have to get approval before spending.','علينا الحصول على الموافقة قبل الإنفاق.'),
('We could reduce the risk with a trial.','يمكننا تقليل المخاطرة بفترة تجربة.')
],[
('We are entitled to a refund.','لنا حق في استرداد المبلغ.'),
('The customer has asked for an alternative.','طلب العميل بديلًا.'),
('We could discuss this opportunity before accepting it.','يمكننا مناقشة هذه الفرصة قبل قبولها.'),
('We have to keep a promise.','علينا الوفاء بوعد.'),
('You have to cancel before the deadline.','عليك الإلغاء قبل الموعد النهائي.'),
('She is entitled to a full refund.','لها حق في استرداد المبلغ كاملًا.'),
('The workshop has made a contribution to costs.','قدمت الورشة مساهمة في التكاليف.'),
('The customer has kept the receipt.','احتفظ العميل بالإيصال.'),
('They asked us to check the rota.','طلبوا منا التحقق من جدول المناوبات.'),
('The workshop could go ahead on Thursday.','يمكن إقامة الورشة يوم الخميس.'),
('We have received the invoice in writing.','تلقينا الفاتورة كتابةً.'),
('We have to pay the outstanding balance.','علينا سداد المبلغ المتبقي غير المسدد.')
]
]

def apply_practice(book, final):
    from riyadh_story import EXTRA_SENTENCES
    sentences=[old+extra for old,extra in zip(SENTENCES,EXTRA_SENTENCES)]
    definitions={w[0].lower():w[1] for c in book['chapters'] for w in c['words']}
    hints={
        'have':'حدّد الفاعل أولًا: المفرد الغائب له صيغة، وI وyou وwe وthey لها صيغة أخرى. المطلوب هنا التعبير عن وجود شيء لدى الفاعل.',
        'obligation':'بعد Do نستخدم الفعل الأساسي. وفي الإثبات انتبه للفرق بين الفاعل المفرد وبقية الضمائر، ثم to والفعل.',
        'requests':'بعد asked يأتي الشخص الذي طُلب منه العمل، ثم to والفعل الأساسي؛ لا نستخدم ing أو الماضي بعد to هنا.',
        'perfect':'هذا حدث اكتمل وله صلة بالآن: اختر الفعل المساعد المناسب للفاعل ثم التصريف الثالث.',
        'pastcontinuous':'هذا فعل كان مستمرًا في الماضي: طابق was أو were مع الفاعل، ثم استخدم ing.',
        'could':'عند اقتراح احتمال باستخدام could يأتي بعدها الفعل الأساسي مباشرة، بلا to أو s أو ing.',
        'byto':'فرّق بين مقدار الانخفاض والقيمة التي وصلنا إليها. اطرح القيمة الجديدة من القديمة لمعرفة مقدار التغير.',
        'entitlement':'تعبير الاستحقاق يحتاج فعل be مناسبًا للفاعل، وentitled ثم حرف الجر الذي يربطه بالحق.'
    }
    def decorate(q):
        meta=q[5]
        if meta.get('mode')=='tiles':
            meta['orderHint']=hints.get(meta.get('rule'),'ابدأ بالفاعل، ثم الفعل، ثم أكمل المعنى. راجع مواضع حروف الجر.')
            return
        terms=[t[5:] for t in meta.get('targets',[]) if t.startswith('word:')]
        needed='؛ '.join(definitions[t.lower()] for t in terms if t.lower() in definitions)
        reasons=[]
        for n,choice in enumerate(q[2]):
            selected=definitions.get(choice.lower().strip(), '')
            if n==q[3]: reasons.append('');continue
            if q[0]=='قواعد': reason=f'«{choice}» لا يناسب هذا التركيب. '+hints.get(meta.get('rule'),'راجع الفاعل وصيغة الفعل وترتيب الكلمات في الجملة.')
            elif selected: reason=f'«{choice}» تعني هنا «{selected}».'+(f' السياق يحتاج معنى: {needed}.' if needed else ' راجع ما تحتاجه الجملة لإكمال معناها.')
            else: reason=f'«{choice}» لا يؤدي المعنى المطلوب في هذا السياق.'+(f' ابحث عن معنى: {needed}.' if needed else ' انتبه للكلمات المحيطة بالفراغ وصيغة التعبير.')
            reasons.append(reason)
        meta['wrongReasons']=reasons
    for i,c in enumerate(book['chapters']):
        assert len(c['questions'])==20
        for q in c['questions']: decorate(q)
        words=c['words']
        for j,w in enumerate(words):
            # Four chapter-local meanings, with no future vocabulary required.
            options=[w[1]]+[words[(j+k)%len(words)][1] for k in (4,8,12)]
            random.Random(600+i*12+j).shuffle(options)
            correct=options.index(w[1])
            q=['مفردات',f'What does “{w[0]}” mean here?\n{w[2].replace("Sami","He")}', options,correct,w[3],{'targets':['word:'+w[0]],'rule':None,'revision':'practice-expansion-v1','mode':'meaning'}]
            q[5]['wrongReasons']=['' if k==correct else f'«{v}» هو معنى «{next(x[0] for x in words if x[1]==v)}». أما «{w[0]}» في المثال: {w[3]}' for k,v in enumerate(options)]
            c['questions'].append(q)
        for j,(sentence,ar) in enumerate(sentences[i]):
            tokens=sentence.split();tiles=tokens[:];random.Random(900+i*12+j).shuffle(tiles)
            if tiles==tokens: tiles=tiles[1:]+tiles[:1]
            # Later chapters retrieve prior structures as well as their new focus.
            rule=c['grammar']['blocks'][0]['id']
            if i==4 and j==4: rule=None # simple past of be, not continuous
            if i>=6:
                if 'could ' in sentence: rule='could'
                elif 'asked ' in sentence: rule='requests'
                elif 'have to ' in sentence: rule='obligation'
                elif 'entitled to' in sentence: rule='entitlement'
                elif ' by ' in sentence or 'fallen to' in sentence: rule='byto'
                elif 'has ' in sentence or 'have ' in sentence: rule='perfect'
            distractors=[sentence, ' '.join(tokens[1:]+tokens[:1]),' '.join(reversed(tokens)), ' '.join(tokens[2:]+tokens[:2])]
            assert len(set(distractors))==4
            q=['تركيب',f'Build the sentence — رتّب الجملة\n{ar}',distractors,0,f'{words[j][0]}: {words[j][1]}. {ar}',{'targets':['word:'+words[j][0]],'rule':rule,'mode':'tiles','tiles':tiles,'revision':'practice-expansion-v1','translation':ar}]
            decorate(q);c['questions'].append(q)
        c['practicePlan']={'multipleChoice':34,'sentenceBuilding':18,'roundSize':8}
    for q in final: decorate(q)
    book['curriculum']['practiceRounds']=8
