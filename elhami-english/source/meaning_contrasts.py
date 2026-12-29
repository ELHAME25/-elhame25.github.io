"""Meaning transfer: same expression, different grammatical or practical context."""
ROWS = [
[
('In “follow the route”, follow means use the route. In “follow the instructions”, it means ___.','act as the instructions say',['walk behind the paper','write a new advertisement','reach a station'],'follow','follow قد تعني يسير خلف شخص، أو يتبع مسارًا، أو يلتزم بالتعليمات. ما بعدها يحدد المعنى.'),
('Which sentence uses connection to mean a relationship, rather than a change between transport lines?','There is a connection between careful preparation and fewer mistakes.',['Our train connection is at the next station.','We missed the connection to the other line.','This route needs one connection.'],'connection','connection هنا علاقة أو صلة؛ في الرحلة قد تعني وصلة انتقال بين خطين. لا نترجمها آليًا بالمعنى نفسه.')
],[
('“The room is in good condition.” What does condition mean here?','its physical state',['a rule you must accept','the first payment','the length of the journey'],'condition','in good condition تعني بحالة جيدة. a condition of the agreement تعني شرطًا في الاتفاق.'),
('“She managed to finish on time.” Managed to means ___.','succeeded in finishing',['became the manager','changed the deadline','asked someone else to finish'],'manage','manage a team: يدير فريقًا. manage to finish: يتمكن من الإنهاء؛ وجود to والفعل يغير المعنى.')
],[
('“We need to restore confidence.” Restore here means ___.','bring confidence back',['repair a book cover','record the payment','take a new photograph'],'restore','restore مع مبنى أو كتاب قد تعني يرمم؛ مع الثقة تعني يعيدها أو يستعيدها.'),
('“Her shift ends at seven.” Which sentence uses shift with a different meaning?','The team will shift its focus to customer needs.',['She works an evening shift.','We take turns covering the early shift.','His delivery shift begins at eight.'],'shift','shift اسم لفترة العمل؛ وقد يأتي فعلًا بمعنى يغيّر أو ينقل. shift its focus: يحوّل تركيزه.')
],[
('“I sent my job application.” Which sentence uses application with a different meaning?','The application on my phone shows the route.',['My job application includes a CV.','Please review the application for this vacancy.','The recruiter received my application.'],'application','application قد تعني طلب تقديم أو تطبيقًا تقنيًا. job وphone تساعدان على اختيار المعنى.'),
('“The supplier is our contact.” Which sentence uses contact as a verb?','Please contact the supplier before noon.',['Our main contact is away today.','We need a contact at the centre.','Her name is listed as the contact.'],'contact','a contact شخص أو جهة للتواصل؛ contact someone فعل بمعنى يتواصل مع شخص، دون to بعده.')
],[
('“Please update the customer.” Here, update means ___.','give the customer the latest information',['ask the customer to wait without explanation','change the customer into a colleague','send only the original advertisement'],'update','an update اسم للمستجدات؛ update someone فعل لإطلاعه على المستجدات. وقد تعني update a record تحديث السجل.'),
('“They resolved the delivery problem.” Which reply confirms a result, rather than only a response?','The chairs have arrived in the agreed room.',['We have read the message.','We have written down the complaint.','We plan to call someone later.'],'resolve','الرد أو تسجيل الشكوى خطوة، لكن resolve the problem تعني التوصل إلى حل؛ لا تساوي مجرد الرد.')
],[
('“I want to book a place.” Book here is ___.','a verb meaning reserve',['a noun meaning a printed text','an adjective meaning expensive','a number of customers'],'book','a book كتاب؛ book a place يحجز مكانًا. بناء الجملة يحدد إن كانت الكلمة اسمًا أو فعلًا.'),
('Which sentence describes one particular experience, rather than work experience in general?','The workshop was an interesting experience.',['I have experience in organising events.','The role requires customer-service experience.','She gained experience through volunteering.'],'experience','experience بمعنى خبرة عامة لا تأخذ an. an experience تعني تجربة محددة يمكن عدها.')
],[
('“We will review the agreement.” Which sentence uses review as a noun?','Please send a short review of the proposal.',['We will review the costs tomorrow.','She asked us to review the terms.','They review the arrangement every month.'],'review','review قد تكون فعلًا: يراجع؛ أو اسمًا: مراجعة أو تقييم. a review وreview the costs لهما بناء مختلف.'),
('In “payment terms”, terms means conditions. In “new English terms”, it means ___.','words or expressions used for particular meanings',['the dates when payments must arrive','amounts already paid','months of unpaid rent'],'terms','terms شروط في agreement أو payment terms، ومصطلحات في English terms؛ السياق يحدد المقصود.')
],[
('“The outstanding balance is 300.” Which sentence uses outstanding to mean excellent?','Her customer service was outstanding.',['An outstanding amount is still unpaid.','We paid the outstanding balance.','The invoice shows an outstanding fee.'],'outstanding','outstanding مع balance أوamount: غير مسدد. مع أداء مميز قد تعني ممتازًا أو استثنائيًا.'),
('“She works at a bank branch.” Which sentence uses branch with a different meaning?','A branch of the tree reaches the window.',['The branch has a new trainee.','Please visit your local bank branch.','The branch opens after staff arrive.'],'branch','branch هنا فرع مؤسسة، ومع tree تعني غصنًا. الكلمات المحيطة تمنع الخلط بين المعنيين.')
]
]

def add_contrasts(book):
    for ci,rows in enumerate(ROWS):
        for j,(prompt,answer,wrong,target,note) in enumerate(rows):
            options=wrong[:];pos=(ci+j)%4;options.insert(pos,answer)
            book['chapters'][ci]['practicePlan']['multipleChoice']=36
            book['chapters'][ci]['questions'].append(['تعبيرات',prompt,options,pos,note,{'targets':['word:'+target],'rule':None,'mode':'contrast','revision':'meaning-transfer-v1','wrongReasons':['' if n==pos else f'«{choice}» لا يطابق استخدام الكلمة في المثال المحدد. '+note for n,choice in enumerate(options)]}])
