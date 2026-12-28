"""A single, evidenced language focus per chapter; no changes to the story."""
from copy import deepcopy

REVISION='story-focus-v1'

FOCI=[
 dict(id='have',label='Have and Has',quote='It has a history',translation='له تاريخ.',
      form='I / you / we / they + have\nhe / she / it + has',
      meaning='في الجملة، has تعني «له»: للكتاب تاريخ. اختيار have أو has يعتمد على الضمير.',
      error='She have an address.',fix='She has an address.',why='has مع he وshe وit؛ وhave مع I وyou وwe وthey.',
      questions=[
       ('The office ___ two entrances.','has',['have','are','having']),
       ('We ___ a clear address.','have',['has','is','having']),
       ('Choose the correct sentence.','She has the details.',['She have the details.','She having the details.','She are the details.']),
       ('They ___ a delivery address.','have',['has','is','having'])],
      tiles=[('رتّب: لدينا عنوان.','We have an address.'),('رتّب: للمكتب مدخلان.','The office has two entrances.')]),
 dict(id='obligation',label='Have to: What Is Required',quote='Do I have to pay three months in advance?',translation='هل يلزمني دفع ثلاثة أشهر مقدمًا؟',
      form='I / you / we / they + have to + verb\nhe / she / it + has to + verb',
      meaning='have to تعني «يلزم أن». يسأل سامي عمّا يلزمه دفعه قبل السكن. بعد Do أو Does نستخدم have.',
      error='Does she has to pay today?',fix='Does she have to pay today?',why='بعد Do أو Does نستخدم have to؛ وفي الجملة المثبتة نستخدم has to مع he وshe وit.',
      questions=[
       ('Do I ___ to pay before moving in?','have',['has','having','had']),
       ('The tenant ___ to give notice.','has',['have','having','are']),
       ('Does she ___ to sign today?','have',['has','having','had']),
       ('We have to ___ the agreement first.','read',['reads','reading','to read'])],
      tiles=[('رتّب سؤالًا: هل يلزمها الدفع اليوم؟','Does she have to pay today?'),('رتّب: يلزمنا مراجعة الاتفاق.','We have to check the agreement.')]),
 dict(id='requests',label='Ask Someone to Do Something',quote='Noura asked him to bring ten people.',translation='طلبت منه نورة إحضار عشرة أشخاص.',
      form='ask + someone + to + verb',
      meaning='لتقول إن شخصًا طلب من آخر فعل شيء: ask ثم الشخص ثم to والفعل. في القصة، him هو الشخص المطلوب منه الفعل.',
      error='She asked me prepare it.',fix='She asked me to prepare it.',why='التركيب هو ask ثم الشخص ثم to والفعل المطلوب.',
      questions=[
       ('The manager asked me ___ the details.','to confirm',['confirm','confirming','confirmed']),
       ('She asked us ___ the invitation.','to prepare',['prepare','preparing','prepared']),
       ('Choose the correct sentence.','They asked him to help.',['They asked him help.','They asked to him help.','They asked him helping.']),
       ('I asked ___ to check the address.','her',['she','hers','herself to'])],
      tiles=[('رتّب: طلبت مني تأكيد أوقات توافري.','She asked me to confirm my availability.'),('رتّب: طلبت المديرة منا مراجعة التفاصيل.','The manager asked us to check the details.')]),
 dict(id='perfect',label='Have Checked: Done and Relevant Now',quote='I have checked the stock.',translation='تحققت من المخزون.',
      form='I / you / we / they + have + past participle\nhe / she / it + has + past participle',
      meaning='في هذا الموقف، التحقق انتهى ونتيجته متاحة الآن. have هنا فعل مساعد، وليست بمعنى «لدي». checked هو التصريف الثالث من check.',
      error='She have confirmed the date.',fix='She has confirmed the date.',why='نستخدم have أو has ثم التصريف الثالث؛ has مع he وshe وit، وhave مع بقية الضمائر.',
      questions=[
       ('The supplier ___ confirmed the time.','has',['have','is','does']),
       ('I ___ checked the stock.','have',['has','am','do']),
       ('We have ___ the details.','checked',['check','checking','checks']),
       ('Choose the correct sentence.','She has confirmed the date.',['She have confirmed the date.','She has confirm the date.','She has confirming the date.'])],
      tiles=[('رتّب: أكدت المورّدة موعد التوصيل.','The supplier has confirmed the delivery slot.'),('رتّب: تحققت من المخزون.','I have checked the stock.')]),
 dict(id='pastcontinuous',label='Was and Were + ing',quote="Imad called again while Sami was trying Murad's number.",translation='اتصل عماد مرة أخرى بينما كان سامي يحاول الاتصال برقم مراد.',
      form='I / he / she / it + was + verb-ing\nyou / we / they + were + verb-ing',
      meaning='نصف فعلًا كان جاريًا عندما وقع حدث آخر: محاولة الاتصال كانت جارية حين اتصل عماد.',
      error='They was waiting.',fix='They were waiting.',why='نستخدم was مع I وhe وshe وit، وwere مع you وwe وthey، ثم الفعل المنتهي بـ ing.',
      questions=[
       ('The driver ___ waiting when I called.','was',['were','has','does']),
       ('They ___ waiting when the message arrived.','were',['was','have','is']),
       ('She was ___ when the phone rang.','speaking',['speak','speaks','spoken']),
       ('Choose the correct sentence.','We were checking the address.',['We was checking the address.','We were check the address.','We checking the address.'])],
      tiles=[('رتّب: كانوا ينتظرون عندما اتصلت.','They were waiting when I called.'),('رتّب: كانت المديرة تتحدث عندما وصلت.','The manager was speaking when I arrived.')]),
 dict(id='could',label='Could + Verb: A Possible Option',quote='Noura could also teach a paid workshop on repairing books.',translation='كان بإمكان نورة أيضًا تقديم ورشة مدفوعة لترميم الكتب.',
      form='could + base verb',
      meaning='في الخطة، could تعرض خيارًا ممكنًا. يأتي بعدها الفعل الأساسي دون to أو s؛ والخيار الممكن ليس وعدًا مؤكدًا.',
      error='We could to offer a workshop.',fix='We could offer a workshop.',why='بعد could يأتي الفعل الأساسي مباشرة: could offer.',
      questions=[
       ('We could ___ an evening workshop.','offer',['to offer','offers','offering']),
       ('The extra session ___ help cover the costs.','could',['is','has','does to']),
       ('Choose the correct sentence.','She could teach the workshop.',['She could teaches the workshop.','She could to teach the workshop.','She could teaching the workshop.']),
       ('We could ___ the timetable before printing it.','review',['reviewing','to review','reviews'])],
      tiles=[('رتّب: يمكننا تقديم ورشة.','We could offer a workshop.'),('رتّب: يمكن للحجوزات الإضافية تغطية التكاليف.','Extra bookings could cover the costs.')]),
 dict(id='byto',label='Reduced By or Reduced To?',quote='reduced by two hundred, to one thousand',translation='خُفّض بمقدار مئتين، ليصبح ألفًا.',
      form='reduce by + the change\nreduce to + the new total',
      meaning='في اتفاق القصة: by 200 تحدد مقدار التخفيض، وto 1,000 تحدد المقابل الجديد. القيمة السابقة كانت 1,200.',
      error='From 1,200 to 1,000: reduced by 1,000.',fix='Reduced by 200, to 1,000.',why='by للمقدار الذي تغيّر؛ to للقيمة النهائية.',
      questions=[
       ('The fee fell from 1,200 to 1,000. It fell ___ 200.','by',['to','at','with']),
       ('The fee fell from 1,200 to 1,000. It fell ___ 1,000.','to',['by','at','with']),
       ('The price fell from 700 to 600. Choose the accurate phrase.','reduced by 100',['reduced by 600','reduced to 100','reduced by 700']),
       ('The price fell from 900 to 750. Choose the accurate phrase.','reduced to 750',['reduced by 750','reduced to 150','reduced by 900'])],
      tiles=[('رتّب: خفضوا المقابل بمقدار 200.','They reduced the fee by 200.'),('رتّب: خفضوا المقابل إلى 1,000.','They reduced the fee to 1,000.')]),
 dict(id='entitlement',label='Be Entitled to: Have a Right',quote='they were entitled to a refund',translation='كان يحق لهم استرداد المبلغ.',
      form='is / are entitled to + noun\nwas / were entitled to + noun',
      meaning='التعبير يعني «يحق له». في القصة كان الاستحقاق بموجب شروط الإلغاء؛ to تأتي قبل الشيء المستحق، مثل a refund.',
      error='They entitled for a refund.',fix='They are entitled to a refund.',why='نحتاج فعل be وحرف الجر to: are entitled to.',
      questions=[
       ('They are entitled ___ a refund under these terms.','to',['for','at','on']),
       ('She ___ entitled to a refund under these terms.','is',['are','have','do']),
       ('After the cancellation, they ___ entitled to a refund.','were',['was','has','does']),
       ('Choose the correct sentence.','We are entitled to a refund.',['We entitled to a refund.','We are entitled for a refund.','We is entitled to a refund.'])],
      tiles=[('رتّب: يحق لهم استرداد المبلغ.','They are entitled to a refund.'),('رتّب: يحق لها استرداد المبلغ.','She is entitled to a refund.')]),
]

def apply_focus(book, final):
    previous={}
    def replace(qs,index,new,id):
        old=deepcopy(qs[index])
        if old[:5]!=new[:5]:
            previous.setdefault(id,old)
            new[5]['revision']=REVISION
        if id in previous:new[5]['revision']=REVISION
        qs[index]=new

    def make(g, data, pos, tiles=False):
        prompt,answer,*rest=data
        wrong=['Incorrect order','Another order','Incomplete sentence'] if tiles else rest[0]
        choices=list(wrong);choices.insert(pos,answer)
        meta={'targets':[],'rule':g['id']}
        if tiles:
            tokens=answer.split(' ');indices=list(range(len(tokens)));indices=indices[::2][::-1]+indices[1::2]
            meta.update(mode='tiles',tiles=[tokens[i] for i in indices])
        return ['تركيب' if tiles else 'قواعد',prompt,choices,pos,g['why'],meta]

    for ci,(c,g) in enumerate(zip(book['chapters'],FOCI)):
        matches=[i for i,t in enumerate(c['text']) if g['quote'] in t]
        assert len(matches)==1,('Story evidence missing',ci,g['quote'])
        para=matches[0]
        focus={k:g[k] for k in ['id','form','meaning','error','fix','why']}
        focus.update(title=g['label'],labelEn=g['label'],examples=[[g['quote'],g['translation']]],
                     fromStory={'quote':g['quote'],'translation':g['translation'],'paragraph':para,'page':para//2})
        c['grammar']={'title':g['label'],'explain':g['meaning'],'examples':focus['examples'],'blocks':[focus]}
        c['outcomes']=[g['meaning']]
        for j in range(4):
            replace(c['questions'],j,make(g,g['questions'][j],c['questions'][j][3]),f'c{ci}q{j}')
        for j in [18,19]:
            replace(c['questions'],j,make(g,g['tiles'][j-18],c['questions'][j][3],tiles=True),f'c{ci}q{j}')
        # Remaining vocabulary/usage items keep their IDs and meanings. Remove broad rule tags.
        for j in range(4,18):
            q=c['questions'][j];meta=q[5]
            if meta.get('rule') and meta.get('targets'):
                meta['rule']=None
            elif meta.get('rule') or not meta.get('targets'):
                replace(c['questions'],j,make(g,g['questions'][j%4],q[3]),f'c{ci}q{j}')
        # The original copy-of-agreement item tested could rather than the rental vocabulary.
        if ci==1:
            j=9;pos=c['questions'][j][3]
            choices=['receipt','route','appointment'];choices.insert(pos,'agreement')
            new=['مفردات','The document recording the agreed rental terms is the ___.',choices,pos,
                 'agreement هو الاتفاق الذي يوضح ما اتفق عليه الطرفان.',{'targets':['word:agreement'],'rule':None}]
            replace(c['questions'],j,new,f'c{ci}q{j}')

    for ci,j,prompt,answer,wrong,note in [
      (1,11,'The room costs more than I can ___.','afford',['confirm','reach','reduce'],'afford تعني القدرة على تحمل التكلفة.'),
      (3,12,"Please ___ to the customer's message before noon.",'reply',['reach','afford','reduce'],'reply to a message تعني يرد على رسالة.')
    ]:
        qs=book['chapters'][ci]['questions'];pos=qs[j][3];choices=list(wrong);choices.insert(pos,answer)
        replace(qs,j,['مفردات',prompt,choices,pos,note,{'targets':['word:'+answer],'rule':None}],f'c{ci}q{j}')

    # Two focused grammar checks are enough. Use the remaining slots for useful words
    # in context, rather than repeating the same grammar question or adding more rules.
    contextual=[
      [("'We are going to Al Murabba.' Al Murabba is our ___.",'destination',['deposit','commitment','receipt']),
       ('Please send a map showing the ___ from the station to the office.','route',['fee','balance','rota'])],
      [('Paying several months at once increases the first ___.','payment',['notice period','route','income']),
       ('Add rent and transport to compare the ___.','total cost',['destination','contact name','delivery slot'])],
      [('Helping on Thursday is a ___ I can keep.','commitment',['receipt','income','landmark']),
       ('Our working hours change. Please confirm your ___ before we set the rota.','availability',['income','approval','storage'])],
      [('The chairs are ready, but the van is busy. We still need a delivery ___.','slot',['deposit','balance','fee']),
       ("After checking the supplier's reply, please ___ the delivery time.",'confirm',['afford','blame','store'])],
      [('The notice on the broken lift says ___.','out of order',['in stock','in advance','in return']),
       ('The driver is at the back, not reception. Meet him at the ___.','loading entrance',['notice period','bank balance','trial period'])],
      [('Ten people booked evening places. These bookings are evidence of ___.','demand',['storage','refunds','expenses']),
       ('Paper bought for the workshop is one of its ___.','direct costs',['bookings','delivery slots','notice periods'])],
      [("Before promising the team's help, get their ___.",'approval',['receipt','advertisement','balance']),
       ('A written plan with costs and dates is a ___.','proposal',['refund','receipt','deadline'])],
      [('Payment has been made. Keep the ___.','receipt',['unpaid invoice','proposal','rota']),
       ('Some money is still unpaid. It is the ___ balance.','outstanding',['refundable','regular','available'])],
    ]
    extras=[
      (0,9,'Before boarding, check that the train is going to your ___.','destination',['deposit','commitment','receipt']),
      (0,17,'I can walk there in ten minutes. The office is ___.','within walking distance',['out of order','in advance','in stock']),
      (1,16,'Under the agreement, the deposit can be returned after the room check. It is ___.','refundable',['outstanding','monthly','limited']),
      (4,14,'Monday no longer works, but both sides want to keep the meeting. We need to ___ it.','reschedule',['refund','afford','blame']),
      (6,17,'Lower bookings could harm the plan. This is a ___ to prepare for.','risk',['receipt','route','shift']),
    ]
    rows=[(ci,j,*data) for ci,data_pair in enumerate(contextual) for j,data in zip([2,3],data_pair)]+extras
    for ci,j,prompt,answer,wrong in rows:
        term='delivery slot' if answer=='slot' else answer
        word=next(w for w in book['chapters'][ci]['words'] if w[0]==term)
        qs=book['chapters'][ci]['questions'];pos=qs[j][3];choices=list(wrong);choices.insert(pos,answer)
        replace(qs,j,['مفردات',prompt,choices,pos,word[3],{'targets':['word:'+term],'rule':None}],f'c{ci}q{j}')

    # Final practice uses only the retained grammar; words and practical phrases remain.
    grammar_indices=[i for i,q in enumerate(final) if q[0]=='قواعد']
    for n,i in enumerate(grammar_indices):
        g=FOCI[n%len(FOCI)]
        replace(final,i,make(g,g['questions'][2],final[i][3]),f'f{i}')
    for n,i in enumerate(range(28,32)):
        g=FOCI[[1,5,4,3][n]]
        replace(final,i,make(g,g['tiles'][1],final[i][3],tiles=True),f'f{i}')
    final[7][5]['rule']='requests'
    # Final usage questions teach a phrase in context, not an extra grammar syllabus.
    for i,prompt,answer,wrong,target,note in [
      (3,'The customer needs a saved record of the details. Choose the suitable reply.',
       'I will send the details in writing.',
       ['I will only explain them verbally.','I will not record the details.','I will leave the date unconfirmed.'],'in writing','in writing تعني كتابيًا، بحيث يمكن الرجوع إلى التفاصيل.'),
      (19,'Despite four cancellations, the workshop can still ___.','go ahead',
       ['get lost','take turns','pay in advance'],'go ahead','go ahead هنا تعني أن الورشة ستقام رغم الإلغاءات.')
    ]:
        pos=final[i][3];choices=list(wrong);choices.insert(pos,answer)
        replace(final,i,['تعبيرات',prompt,choices,pos,note,{'targets':['word:'+target],'rule':None}],f'f{i}')

    kept={g['id'] for g in FOCI}
    for c,g in zip(book['chapters'],FOCI):
        for q in c['questions']:
            assert q[5].get('rule') in (None,g['id']),('Unrelated chapter rule',q)
    for q in final:assert q[5].get('rule') in kept|{None}
    book['previousQuestions']=previous
    book['curriculum']['assessmentRevision']=REVISION
    book['curriculum']['grammarFocusCount']=len(FOCI)
