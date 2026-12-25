// Airplane Mode: everything anybody says in Wherish or about it (the language itself is in space-wherish.js), sprinkled
// over the feed, the replies, the messages, the story and the channels of the Elsewhere.
//   say(original, translation, how it was said, true to show it word for word as well)
// Originals use only words from the list in space-wherish.js, and names; the build checks that. What stands outside
// ~ ~ is not Wherish and is shown as it is.
window.AM = window.AM || {};

(function (X) {
  'use strict';
  const say = X.say;

  // ---------- posts ----------
  X.FEED.push(
    // already there when you board
    { id: 'x127', by: 'zaz', early: true, tags: ['travel', 'science'], vibe: 'wholesome',
      text: "Some of our passengers write in Wherish. That's what people spoke out here before anybody visited. Tap Translate, and your phone will do its best. It's a good phone. Last week it translated a sneeze.",
      replies: [ { by: 'gorb', text: say("plim plim plim!", "Hello, goodbye, hello!", 'waving') }, { by: 'sputter', text: "I already know one word. Plim. Beep." } ] },
    { id: 'x128', by: 'zib', scene: 'alley', early: true, tags: ['travel', 'food', 'art'], vibe: 'memes',
      text: "found a street where every sign is in wherish. the pink one says coffee. the green one says not coffee. finally, an honest neighborhood. three moons out of five",
      replies: [ { by: 'gleeb', text: "The BLUE one is MINE! It says HOUSES! It says it TWICE, so there's MORE THAN ONE!" }, { by: 'edna', text: say("wim kofoo, pobo. mib leem.", "One coffee for me, please. With a star in it. Love, Edna") } ] },
    { id: 'x129', by: 'edna', early: true, tags: ['pets'], vibe: 'wholesome',
      text: say("~pudding! wuhla ga zo? ma hudda glibb. zeep zu hubba, pobo.~ Love, Edna", "Pudding! Where are you? I have fish. Come home, please. Love, Edna", 'called out of a window'),
      replies: [ { by: 'fenn', text: "Fenn: she's behind you. Also Fenn: she's also in front of you." }, { by: 'gill', text: say("glibb?", "Which fish.", 'very quietly') } ] },

    // the language, and how people get on with it
    { id: 'x130', by: 'zib', tags: ['food', 'travel'], vibe: 'memes',
      text: say("zib.", "i have now eaten at all nine hundred restaurants on this planet. in one of them the bread was warm. two moons out of five", 'with a sigh'),
      replies: [ { by: 'jar', text: "Wherish is a very efficient language when it's disappointed." }, { by: 'gorb', text: say("wuhla ga fuvva pabba?", "Which one had the warm bread?") } ] },
    { id: 'x131', by: 'wta', tags: ['travel', 'weird'], vibe: 'memes',
      text: say("plim, fwipbo fwipbo. ko ga blub zu bobo. tum zo oob plonk. tum plonk oob zo. nu blubba mib plonk. nu dabba zomu nimmo zu plonk. plonk ga nu zomu mibbo.", "Mind the gap.", 'over a loudspeaker', true),
      replies: [ { by: 'blorp', text: "too late" }, { by: 'fib', text: "it already knows my name" } ] },
    { id: 'x132', by: 'sputter', tags: ['science', 'travel'], vibe: 'wholesome',
      text: "I have been learning Wherish from an old radio. Ma nomba zomu flib. I believe it means \"good morning\". Beep.",
      replies: [ { by: 'fib', text: "how did you find out" }, { by: 'zaz', text: "Close enough, sweetheart. Good morning!" } ] },
    { id: 'x133', by: 'brock', tags: ['travel', 'business'], vibe: 'memes',
      text: "I'm practically fluent in Wherish! I walked up to the mayor of Fourth Moon, shook every one of his hands and said GRUBNIT! He was speechless! So I said it to his mother!",
      replies: [ { by: 'zaz', text: "Brock. Sweetheart. No." }, { by: 'gorb', text: "That's what I said when I dropped the shed on my foot." } ] },
    { id: 'x134', by: 'gleeb', tags: ['business'], vibe: 'memes',
      text: "HUBBA HUBBA! That's Wherish for TWO HOUSES! And we HAVE two houses! One of them has a DOOR! It's a door to the OTHER one!",
      replies: [ { by: 'edna', text: say("wim hubba, pobo.", "I only need the one, dear. Love, Edna") } ] },
    { id: 'x135', by: 'jar', scene: 'lesson', tags: ['science', 'art'], vibe: 'neutral',
      text: "Wherish for beginners, lesson one. There are three numbers: wim, which is one, wim wim, which is many, and Fish. I have taught this for three hundred years. Nobody has ever asked about Fish.",
      replies: [ { by: 'trip', text: "47 TO FISH! I've been saying it for YEARS!" }, { by: 'gill', text: "Finally." } ] },
    { id: 'x136', by: 'doug', tags: ['art'], vibe: 'drama',
      text: "Hot take: Wherish isn't writing. Somebody put down a wet mug, and somebody else took it personally.",
      replies: [ { by: 'jar', text: "That's exactly how it started, and we celebrate the mug every spring." } ] },
    { id: 'x137', by: 'solenne', tags: ['art'], vibe: 'wholesome',
      text: say("~hollis. bobo oob ma. ma oob zo.~ 💛", "Hollis. Everybody looks at me. I look at you. 💛", 'shining'),
      replies: [ { by: 'fenn', text: "Fenn: I didn't even need the translation. Also Fenn: I'm crying in both languages." } ] },
    { id: 'x138', by: 'fib', tags: ['weird'], vibe: 'memes',
      text: say("ma nu ga oon plonk. ko nu ga ma. ko ga fib.", "i'm not in the vent. that isn't me. that's just a noise", 'whispered', true),
      replies: [ { by: 'doug', text: "\"Fib\" means \"noise\". He signed it." } ] },
    { id: 'x139', by: 'gorb', tags: ['weird'], vibe: 'memes',
      text: say("klonk klonk! wuhbo ga la? glonk. glonk wuhbo? nu: glonk, klonk, plonk!", "Knock knock! Who's there? Planet. Planet who? No: planet, door, hole!", 'already laughing'),
      replies: [ { by: 'jar', text: "This joke only works in Wherish. I'm being generous with \"works\"." }, { by: 'edna', text: say("hibba hibba hibba hibba!", "I had to sit down, dear. Love, Edna") } ] },
    { id: 'x140', by: 'iris', tags: ['weird', 'art'], vibe: 'memes',
      text: say("oo.", "i can see you from here. you look comfortable. don't get up", 'without blinking'),
      replies: [ { by: 'fib', text: "how do i translate it back" } ] },
    { id: 'x141', by: 'weather', tags: ['weird'], vibe: 'neutral',
      text: say("[COSMIC WEATHER BOT] ~dib: glump, mib blish. noomf: hoomf hoomf.~", "[COSMIC WEATHER BOT] TODAY: GLOOMY, WITH RAIN. TONIGHT: HUGS, HEAVY AT TIMES.", 'flat, but it means well'),
      replies: [ { by: 'blorp', text: "finally some good weather" } ] },
    { id: 'x142', by: 'vanta', tags: ['art', 'fashion'], vibe: 'drama',
      text: "There is no word for beige in Wherish. I have never felt so understood by a language.",
      replies: [ { by: 'fenn', text: "Fenn: I'm learning it today. Also Fenn: I'm learning it NOW." } ] },
    { id: 'x143', by: 'thad', tags: ['business'], vibe: 'memes',
      text: "In Wherish, \"now\", \"later\" and \"Tuesday\" are the same word. I've moved the whole company over to it. We haven't missed a deadline since. We haven't met one either.",
      replies: [ { by: 'wta', text: "Our timetable is written in it." } ] },
    { id: 'x144', by: 'hayley', tags: ['fitness', 'sports'], vibe: 'memes',
      text: say("ZIVVA! ZIVVA! ZIVVA! NU DOMP! TUM: BLIMF!", "RUN!! RUN!! RUN!! DON'T STOP!! AND THEN: SNACKS!!", 'out of breath'),
      replies: [ { by: 'edna', text: say("mib dimf!", "With a scarf! Love, Edna") } ] },
    { id: 'x145', by: 'edna', tags: ['food'], vibe: 'wholesome',
      text: "My grandson has taught me a new word: frimble. It means to worry about an oven you left on in another dimension. So I went over and looked. It was on. There was a pie in it. Love, Edna",
      replies: [ { by: 'gorb', text: "That was my pie." } ] },
    { id: 'x146', by: 'zaz', tags: ['travel'], vibe: 'wholesome',
      text: "A passenger asked me for a hoomf. That's a hug with at least three arms in it. I've got four, so he got one and a third.",
      replies: [ { by: 'sputter', text: "I would like the other two thirds, please. Beep." } ] },
    { id: 'x147', by: 'fib', tags: ['weird'], vibe: 'memes',
      text: "a zumple is when you make a mess but you were helping. so it wasn't a crime. it was a zumple. i helped the wall be open",
      replies: [ { by: 'soup', text: "The court has looked it up. Three years." } ] },
    { id: 'x148', by: 'wta', tags: ['travel'], vibe: 'neutral',
      text: "Passengers are asked not to mloop. To mloop is to leave without saying goodbye. The wormhole does it every morning, and it has been spoken to.",
      replies: [ { by: 'fib', text: "mloop" } ] },
    { id: 'x149', by: 'gill', tags: ['weird'], vibe: 'memes',
      text: "BREAKING: There is a word for the thing that was in your hand a second ago. It's \"flumbit\". BREAKING: Gill has lost the word.",
      replies: [ { by: 'edna', text: "It's on your head, dear. Love, Edna" } ] },
    { id: 'x150', by: 'wub', tags: ['music'], vibe: 'memes',
      text: say("wub. wub wub. wub wub wub wub.", "wrote a song about a guy who writes a song. it's about me. it's called wub", 'at 128 beats per minute', true),
      replies: [ { by: 'jar', text: "This is also an old Wherish poem. It's about bees." } ] },
    { id: 'x151', by: 'fenn', tags: ['fashion'], vibe: 'memes',
      text: say("Fenn: ~dimf. dimf dimf. dimf dimf dimf dimf.~ Also Fenn: I understood that, and no.", "Fenn: I'm only going in to look at the hats. Also Fenn: I understood that, and no.") },
    { id: 'x152', by: 'trip', tags: ['sports'], vibe: 'memes',
      text: say("IT'S GRAVBALL! ~flomp! flomp! yibla! nu, flomp!~ And that's 12 to FISH!", "IT'S GRAVBALL! HE'S DOWN! HE'S DOWN! HE'S GOT IT! NO, HE'S DOWN! And that's 12 to FISH!", 'by one mouth out of three') },
    { id: 'x153', by: 'soup', tags: ['food'], vibe: 'neutral',
      text: "RULING: In Wherish, \"sloob\" means soup. It's also how you address a judge. I didn't write the language. I merely enjoy it.",
      replies: [ { by: 'blorp', text: "yes sloob" } ] },
    { id: 'x154', by: 'zib', tags: ['travel'], vibe: 'memes',
      text: "the local word for hello is plim. the word for goodbye is plim plim. a man greeted me twice and i had to leave the party. two moons out of five",
      replies: [ { by: 'gorb', text: say("plim! plim! plim!", "Hello! Oh no. Goodbye! Oh no. Hello!") } ] },
    { id: 'x155', by: 'sputter', tags: ['science'], vibe: 'wholesome',
      text: "There is no word for \"the\" in Wherish. They looked everywhere for it. In the end they left a space where it would go. I think about that space a lot. Beep.",
      replies: [ { by: 'edna', text: say("zo ga yimma, yimma bo.", "You are a very good satellite, dear. Love, Edna") } ] },
    { id: 'x156', by: 'jar', tags: ['science'], vibe: 'neutral',
      text: "A reader asks what \"snorf\" means. It means to fall asleep sitting up, with great confidence. I won't point, but somebody a few rows ahead of you is doing it beautifully.",
      replies: [ { by: 'blorp', text: say("snorf snorf snorf", "zzzzzz. what. who said snorf", 'face down') } ] },
    { id: 'x157', by: 'blorp', tags: ['gaming'], vibe: 'memes',
      text: "some guy called me a puddle in wherish. joke's on him that's just my name",
      replies: [ { by: 'doug', text: "Mine means \"flat\". We should start a club." } ] },
    { id: 'x158', by: 'gorb', tags: ['weird'], vibe: 'memes',
      text: "Wherish only has three numbers, so counting my kids is easy now! First we had one! Then we had many! And as of last summer, it's Fish!",
      replies: [ { by: 'zaz', text: "That's Fish lunchboxes, every single morning." } ] },
    { id: 'x159', by: 'zib', tags: ['art'], vibe: 'memes',
      text: "looked up my own name in the wherish phrasebook. it means \"meh\". i have never felt so reviewed. three moons out of five",
      replies: [ { by: 'edna', text: "I'm sure that your mother meant it kindly, dear. Love, Edna" } ] },
    { id: 'x160', by: 'hollis', tags: ['food'], vibe: 'wholesome',
      text: say("plim, mibbo. ko pabba ga yimma. nubo mloop.", "Come on in, hon. The pie's good. Nobody has ever left.", 'slowly', true) },
    { id: 'x161', by: 'iris', tags: ['travel', 'art'], vibe: 'wholesome',
      text: "There is a word in Wherish for the moment when you look out of a plane and forget what you were worried about. It's \"oobla\". It also means \"window\". They never needed two words for that." },
    { id: 'x162', by: 'gleeb', tags: ['business'], vibe: 'memes',
      text: say("GLEEB! GLEEB GLEEB! GLEEB GLEEB GLEEB!", "WE BUY! WE SELL! IT'S THE SAME WORD! HALF THE TIME WE DON'T KNOW WHICH ONE WE'RE DOING!", 'at the top of his voice'),
      replies: [ { by: 'thad', text: "This is the purest business I've ever read." } ] },
    { id: 'x163', by: 'thad', tags: ['business'], vibe: 'drama',
      text: "\"Thad\" means \"copy\" in Wherish. People think that bothers me. It only bothers one of me, and we've let him go." },
    { id: 'x164', by: 'sputter', tags: ['travel'], vibe: 'wholesome',
      text: say("ma oob fwip. fwip ga wibbet. zo ga oon ko fwip. plim, zo.", "I see a plane. The plane is small. You are in this plane. Hello, you.", 'very carefully'),
      replies: [ { by: 'zaz', text: "Every word was right, sweetheart. Every single one." } ] },
    { id: 'x165', by: 'blorp', tags: ['gaming'], vibe: 'memes',
      text: say("MUMBA. mumba. mumba mumba. MUMBA. nu glim.", "MOM. mom. mom mom. MOM. never mind", 'through a wall'),
      replies: [ { by: 'fenn', text: "Fenn: what did he want? Also Fenn: we'll never know." } ] },
    { id: 'x166', by: 'zaz', scene: 'rings', tags: ['travel', 'art'], vibe: 'wholesome',
      text: say("oobla! oobla! womp fweem oobla!", "Everybody, look out of the window! Quick! No, the OTHER window!", 'running down the aisle'),
      replies: [ { by: 'doug', text: "It went past me edge-on. I saw a line. Lovely line." } ] },
    { id: 'x167', by: 'wta', tags: ['travel', 'weird'], vibe: 'neutral',
      text: "Our emergency exits are marked in Wherish. One of these says \"door\". Please choose before you open anything.",
      poll: [say('glonk', 'planet'), say('klonk', 'door'), say('plonk', 'hole')],
      replies: [ { by: 'fib', text: "i picked hole" }, { by: 'zaz', text: "The one in the middle, everybody. The MIDDLE one." } ] }
  );

  // ---------- and under posts that were there before ----------
  const UNDER = {
    x03: { by: 'gill', text: say("womp glibb.", "That's a big fish. I'd like a word with him.") },
    x15: { by: 'trip', text: say("zivva! zivva! womp zivva!", "SHE'S RUNNING! SHE'S RUNNING! SHE'S RUNNING BIG!") },
    x19: { by: 'iris', text: say("yib.", "yes. that's how everything out here got started") },
    x21: { by: 'edna', text: say("leem leem leem leem!", "Look at you all! Has everybody eaten? Love, Edna") },
    x34: { by: 'zaz', text: say("hoomf?", "Has anybody tried giving it a hug?") },
    x41: { by: 'sputter', text: say("snorf, glonk glonk.", "Sleep well, little planets. Beep.") },
    x60: { by: 'wta', text: say("ko nu ga klonk. ko ga plonk.", "That isn't a door. That's a hole. Please don't use it.", '', true) },
    x64: { by: 'iris', text: say("plim, zo.", "hello, you") },
    x67: { by: 'gorb', text: say("uppa ga mamu!", "The sense of up is mine!") },
    x70: { by: 'edna', text: say("snoof snoof, mibbo.", "I'll smell the toast for both of us, dear. Love, Edna") },
    x77: { by: 'iris', text: say("shuu.", "i heard it once. it was you, breathing") },
    x84: { by: 'gorb', text: say("yimma! yimma! yimma!", "Congratulations! Congratulations! Congratulations!") },
    x89: { by: 'zaz', text: say("hoomf.", "That's a hug, little one. It's got four arms in it.") },
    x102: { by: 'edna', text: say("zo ga wibbet smoo blorp.", "You're the sweetest little puddle I know, dear. Love, Edna", '', true) },
    x114: { by: 'zaz', text: say("shuu, bobo. snorfbo.", "Shhh, everybody. Let them sleep.") },
    x117: { by: 'vanta', text: say("smoo.", "If I am to have a favourite in this galaxy, it is the hamster.") },
    x121: { by: 'edna', text: say("mirra ga bo. bo ga skeeb.", "The cat is right, dear. Love, Edna", '', true) },
    x125: { by: 'iris', text: say("womp doug.", "the same doug, only more of him", '', true) }
  };
  X.FEED.forEach(p => { if (UNDER[p.id]) p.replies = (p.replies || []).concat(UNDER[p.id]); });

  // ---------- replies to what the player posts ----------
  const T = X.REPLIES.topics;
  // about the language: the player used one of its words, or asked
  T.wherish = [
    ["jar", "You pronounced that very well. I could hear it from here. I'm a brain, I hear everything."],
    ["jar", "It's older than writing. We know, because we asked it."],
    ["zaz", "You said it perfectly! Somebody in row 12 is wiping their eyes. All of them."],
    ["zib", "your grammar has character. the character is a chair falling down some stairs. two moons out of five"],
    ["gleeb", "THAT'S A GOOD WORD! HOW MUCH? We buy words! We buy them by the POUND!"],
    ["edna", say("plim, plim, plim!", "Hello, goodbye, hello! Oh, you speak it beautifully. Love, Edna")],
    ["sputter", "I know that word! I know that one! Beep!"],
    ["doug", "It's circles. You're all reading circles."],
    ["brock", "I speak it too! GRUBNIT! And hello to you as well!"],
    ["blorp", "my mom heard u say that. she wants to know if u eat enough"],
    ["fenn", "Fenn: what did they say? Also Fenn: something nice about my hats. Fenn: they did NOT."],
    ["wta", "Your message has been passed on in all eleven dialects. Two of them took it personally."],
    ["gill", "BREAKING: Passenger learns a word. BREAKING: Gill forgets the same word. The number of words stays the same."],
    ["thad", "I learned Wherish in one day. There were fourteen of me."],
    ["fib", "don't say that one near the vents"],
    ["vanta", "A visitor who makes an effort. How quaint."],
    ["wub", "that word is in f sharp"],
    ["hayley", "SAY IT LOUDER!! SAY IT FASTER!! THAT'S CARDIO!!"],
    ["iris", say("oo, zo!", "i saw your lips move when you read that")],
    ["gorb", "Our youngest said her first word this morning! It was \"grubnit\"! We're so proud! We're a bit worried!"],
    ["trip", "Left mouth says PLIM! Right mouth says PLIM! Middle mouth says that's GOODBYE! WHO'S LEAVING?"],
    ["soup", "The court accepts statements in Wherish, in English and in croutons."],
    ["weather", "[COSMIC WEATHER BOT] LANGUAGE: PATCHY. UNDERSTANDING EXPECTED BY THURSDAY."],
    ["zaz", "If you get stuck, just say it twice. Then it means \"many\", and people nod."],
    ["jar", "Careful with that one near a wormhole. It might answer."]
  ];
  // the player wrote the whole post in Wherish
  T.accent = [
    ["jar", "A lovely accent. You wrote \"soup\" where you meant \"Tuesday\", but so did our last four presidents."],
    ["zaz", "Your Wherish is coming along! I read it out to the whole cabin. We've had to hand out tissues."],
    ["zib", "readable. you dot your moons like a tourist. three moons out of five, and you can keep those too"],
    ["blorp", "wait u write it better than me. mom is gonna be unbearable about this"],
    ["vanta", "Such beautiful handwriting. Such a pity about what it says. How quaint."],
    ["gleeb", "DID YOU JUST AGREE TO BUY A MOON? IT LOOKS LIKE YOU AGREED TO BUY A MOON!"],
    ["brock", "I read every word! I didn't understand any of them! I've never agreed with anything more!"],
    ["fenn", "Fenn: what a beautiful poem. Also Fenn: I think it's about a snack."],
    ["doug", "Thirty circles and a triangle. I feel exactly the same way."],
    ["sputter", "You wrote in Wherish. I read it three times. I understood it twice. Beep."],
    ["soup", "The court has had this translated. The court would like to apologize to your sock."],
    ["fib", say("nu nu nu nu", "ok but who told you about the vent", 'whispered')],
    ["thad", "All fourteen of us read that. We've come away with nine different meetings."],
    ["wta", "Thank you for writing in Wherish. Your post will be read out at every stop, including the one that isn't there."],
    ["gorb", say("hibba hibba hibba!", "Ha! That's the best joke I've heard all day! Wait, was it a joke?")],
    ["hayley", "LOOK AT THOSE MOONS!! LOOK AT THAT SPIRAL!! PERFECT FORM!!"],
    ["iris", "I watched you write that. You stuck your tongue out a little. It helped."],
    ["wub", say("wub! wub!", "i don't know what it says but i can dance to it")],
    ["weather", "[COSMIC WEATHER BOT] GRAMMAR: SUNNY. SPELLING: SCATTERED. ACCENT: ADORABLE."],
    ["gill", "BREAKING: Somebody has written something in Wherish. Gill can read it. Gill just doesn't want to."],
    ["edna", say("fweem blub blub!", "What lovely words, dear. I've put them up next to the lamp. Love, Edna")],
    ["trip", "Left mouth read it out! Right mouth read it backwards! It's better backwards! It's a RECIPE!"]
  ];
  // one or two of these among the answers to anything else
  const SPRINKLE = {
    food: [["edna", say("nomba, nomba, nomba!", "Eat, eat, eat! You're traveling. Love, Edna")], ["fib", say("ma nu nomba ko. ma nomba ubba ko.", "i didn't eat this one. i ate the other one", '', true)], ["zib", say("zib zib.", "it was food in the way that a parking lot is a view")]],
    plane: [["gorb", say("fwip fwip fwip!", "Three planes walk into a bar! The bar was a bit low!", 'already laughing')], ["iris", say("ma oob zomu fwip.", "i can see your plane. it's the brave little one with the lights on")]],
    view: [["iris", say("oobla, oobla.", "yes. look out of it a little longer. it likes you")]],
    selfie: [["edna", say("fweem fwizz!", "What a face! I've put it next to the lamp. Love, Edna")]],
    pet: [["edna", say("mirra? mirra! MIRRA!", "Is that a cat? It's a cat! It might be a cat! Love, Edna")], ["fenn", say("Fenn: ~smoo.~ Also Fenn: ~smoo smoo.~", "Fenn: cute. Also Fenn: I would die for it.")]],
    work: [["thad", say("grunka grunka grunka.", "I love it. More of that. Put all of me on the call.")]],
    sports: [["trip", say("womp! womp womp! glibb!", "BIG! HUGE! FISH! What a SCORE!", 'by all three mouths')]],
    music: [["wub", say("wub wub wub wub", "this goes hard. and i'd know, i have no bones")]],
    love: [["hayley", say("LOOF! LOOF LOOF! LOOF LOOF LOOF!", "LIKE!! LOVE!! THERE'S NO WORD FOR THE THIRD ONE!!")]],
    complaint: [["soup", say("grumf. grumf grumf. domp.", "Guilty. Very guilty. Court is over.")]],
    question: [["jar", say("yib. nu. tum.", "Yes. No. Or possibly Tuesday.", '', true)]],
    hottake: [["doug", say("nu.", "I have thought about this for eleven years. I have read everything there is to read about it. I have asked my wife. No.", 'flatly')]],
    achievement: [["gorb", say("yimma yimma yimma! pabba!", "So proud of you! This calls for a barbecue!")]],
    excited: [["trip", say("yib! yib! nu! yib!", "YES! YES! Middle mouth says no! YES!")]],
    greeting: [["zaz", say("plim, plim! plim!", "Hello, goodbye, and hello again! It was a short flight.")], ["sputter", say("plim.", "Hello. I have been practicing that all day. Beep.")]],
    gaming: [["blorp", say("nu domp. nu snorf. jibba.", "no breaks. no sleep. only game")]],
    fitness: [["hayley", say("ZIVVA ZIVVA ZIVVA!", "FASTER!! THAT'S IT!! NOW DO IT UPHILL!! SPACE HAS HILLS!!")]],
    fashion: [["fenn", say("Fenn: ~dimf.~ Also Fenn: ~dimf uppa dimf.~", "Fenn: it needs a hat. Also Fenn: the hat needs a hat.", '', true)]],
    tech: [["fib", say("ma nu flepp ko klik.", "i didn't touch that button. it was already like that")]],
    weather: [["weather", say("[COSMIC WEATHER BOT] ~fuvva! nu. brrib! nu. blish.~", "[COSMIC WEATHER BOT] HOT! NO. COLD! NO. WET.")]],
    sleep: [["blorp", say("snorf.", "u should. i do it all day, i'm basically a pro")]],
    photo: [["gleeb", say("GLEEB? GLEEB! GLEEB!", "IS THAT FOR SALE? IT IS NOW! SOLD!")]],
    space: [["sputter", say("ma oob glonk. glonk ga wibbet eb fweem.", "I can see your planet. It is small and beautiful. Beep.")]]
  };
  Object.keys(SPRINKLE).forEach(k => { T[k].push(...SPRINKLE[k]); });
  X.REPLIES.generic.push(
    ["iris", say("oo?", "hello. yes. you, with the phone")],
    ["brock", say("grubnit!", "Well said! I learned that word today! I've been saying it to everybody!", 'proudly')],
    ["wta", say("nu mloop, pobo.", "Please don't leave without saying goodbye.")],
    ["vanta", say("nu.", "I would rather not say it in a language that you can read.")],
    ["gill", say("glibb.", "BREAKING: Fish agrees.")]);
  const more = { chaos: say("nu. yib. nu.", "no. yes. no. ask me again tomorrow"), wholesome: say("hoomf hoomf.", "Come here. That's a hug. That's two."), contrarian: say("nu nu nu.", "No. But I enjoyed it.") };
  Object.keys(more).forEach(v => { X.REPLIES.followup[v].push(more[v]); });
  X.REPLIES.quote.push(say("oo! oo! oo!", "everybody look at this. closer. no, closer"));
  X.REPLIES.prompts.push('A word that should exist:', 'How I\'d say hello to an alien:');

  // ---------- story: new beats go at the very end, because running flights remember them by their position ----------
  const ST = X.STORY;
  // Blorp's mother gets hold of his phone. She only speaks Wherish, and so do the three answers.
  ST.dms.mom = { with: 'blorp',
    messages: [say("plim. ma ga blorpmu mumba.", "Hello. I am the mother of the puddle.", 'firmly', true),
      say("zo ga fa wuhbo blubba mib blorp noomf noomf?", "Is it you who keeps him up all night?", 'very firmly'),
      "omg DON'T answer that. that's my mom. u don't even speak wherish. just press something. NOT THAT ONE"],
    choices: [
      { label: say("zomu snorfla ga fweem. ma yumba hubba oon ko.", "Your blankets are beautiful, and I would like to live in one."), set: { mom: 'closet' },
        reply: [say("fweeb! nubo oob mamu snorfla snorfla!", "At last! Somebody has noticed the blankets!"), "what did u SAY to her. she's clearing out the closet. for YOU"] },
      { label: say("ma ga lumbo lumbo lumbo oon dimf.", "I am nine hundred spoons in a coat."), set: { mom: 'spoons' },
        reply: [say("mamu wim loofbo ga lumbo lumbo.", "My first husband was spoons.", 'looking out of a window'), "MOM?? you never told me about the spoons"] },
      { label: say("ma grakk zo! tum dib, mib pabba!", "I challenge your whole family to a duel, at breakfast!"), set: { mom: 'duel' },
        reply: [say("yib. zeep. hudda zomu pabba.", "Accepted. Bring your own breakfast.", 'smiling'), "dude. she has never lost. she's mostly vinegar"] }
    ] };
  ST.beats.push(
    { at: 0.415, dm: 'mom' },
    { at: 0.485, fx: 'tongue', post: { id: 'xs_tongue', by: 'overheard', likes: 131000,
      text: "I've found the language button. It was stuck behind the volume. Let's see how you all like needing a phrasebook.",
      replies: [ { by: 'fenn', text: "Fenn: who took the letters? Also Fenn: I look GREAT in this." }, { by: 'edna', text: say("tum ma oob glim glim!", "Oh good, now I can read everything! Love, Edna") } ] } },
    { at: 0.497, post: { id: 'xs_tongue2', by: 'doug', likes: 9000,
      text: "For one whole minute, everything on here was circles. The best minute of my life. I won't be taking questions." } },
    { at: 0.644, when: f => f.mom === 'closet', post: { id: 'xs_mom_a', by: 'blorp', likes: 24000,
      text: "so @{handle} lives in our closet now. mom made them a sandwich. she has never made ME a sandwich", replies: [ { by: 'edna', text: "What a good mother. Love, Edna" }, { by: 'fib', text: "wait. which closet" } ] } },
    { at: 0.645, when: f => f.mom === 'spoons', post: { id: 'xs_mom_b', by: 'blorp', likes: 24000,
      text: "mom won't stop talking about @{handle}. \"nine hundred, in ONE coat\", she keeps saying. she's humming. i've never heard her hum", replies: [ { by: 'soup', text: "I would like to meet this passenger. For legal reasons." }, { by: 'gleeb', text: "NINE HUNDRED! WHO'S SELLING?" } ] } },
    { at: 0.646, when: f => f.mom === 'duel', post: { id: 'xs_mom_c', by: 'blorp', likes: 24000,
      text: "reminder that @{handle} fights my mom at breakfast. bring snacks. bring a mop", replies: [ { by: 'trip', text: "WE'LL BE CALLING IT LIVE! All three of us have money on MOM!" }, { by: 'zaz', text: "I'll put out some extra cushions." } ] } },
    { at: 0.665, pa: say("plim, bobo. ma ga fwip bolbo. oobla: womp glibb. nu flepp, pobo.", "Hello, everybody, this is your captain. If you look out of the window, there's a very large fish. Please don't wave at it. It takes waving very seriously.", '', true), chime: true });
  const chips = ST.recapChips, MOM = { closet: 'Lives in a closet at Blorp\'s', spoons: 'Is nine hundred spoons in a coat', duel: 'Has a duel at breakfast' };
  ST.recapChips = (f, sent, winner, open) => {
    const out = chips(f, sent, winner, open);
    if (sent.mom) out.splice(Math.max(0, out.length - 1), 0, MOM[f.mom] || 'Left a puddle\'s mother on read');
    return out;
  };
  ST.trends.push({ tag: 'PlimPlim', from: 0, base: 24000, grow: 60000 });
  ST.trendQ.PlimPlim = 'plim|wherish';

  // ---------- a channel to learn it from ----------
  X.CHANNELS.push({ id: 'wherish', no: 225, name: 'Wherish for Visitors', sub: 'Lesson one, again', told: true, scene: 'lesson', bg: '#1E2A20', color: '#FFE27A', voice: { pitch: 0.8, rate: 0.9 },
    ticker: ['NOW, LATER AND TUESDAY ARE THE SAME WORD', "THERE IS NO WORD FOR \"THE\"", 'PLEASE STOP SAYING GRUBNIT TO THE MAYOR', 'HOMEWORK: ONE MOON'],
    scripts: [
      [['Professor Jar', "Welcome to Wherish for Visitors. Repeat after me: ~plim.~"], ['Professor Jar', "Very good. That was \"hello\"."], ['Professor Jar', "And once more: ~plim.~"], ['Professor Jar', "Now you have said goodbye. He's leaving. You've upset him."]],
      [['Professor Jar', "Today, numbers. ~wim.~ One."], ['Professor Jar', "~wim wim.~ Many."], ['Professor Jar', "And Fish."], ['Professor Jar', "Please hold your questions about Fish."], ['Professor Jar', "I've been holding mine for three hundred years."]],
      [['Professor Jar', "A useful question: ~wuhla ga mamu flib?~ Where is my sock?"], ['Professor Jar', "And the usual answer: ~oon mamu nom.~"], ['Professor Jar', "In my mouth."], ['Professor Jar', "You'll hear that more often than you'd like."]],
      [['Professor Jar', "~glonk~ is a planet. ~klonk~ is a door. ~plonk~ is a hole."], ['Professor Jar', "Please take care not to mix them up."], ['Professor Jar', "My last class walked into Saturn."], ['Professor Jar', "It was such a good class."]]
    ] });
})(AM.SPACE);
