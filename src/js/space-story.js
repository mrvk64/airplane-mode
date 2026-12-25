// Airplane Mode: the space world's story, paced to the length of the flight like story.js (see there for the format).
// Someone has the remote control for reality and keeps pressing buttons. `fx` on a beat changes the whole app for
// about a minute (see FX in space-ui.js), `clip` on a post shows a channel, `scene` a picture from site/space.
window.AM = window.AM || {};
AM.SPACE = AM.SPACE || {};
AM.SPACE.STORY = {};

// ---- what happened before you boarded ------------------------------------------------------------
AM.SPACE.STORY.backlog = [
  { id: 'xb1', ago: 1310, by: 'zib', scene: 'rings', likes: 54000,
    text: "went to saturn. everyone said see the rings, so i saw the rings. it's gravel. it's gravel with a publicist. two moons out of five and it has a hundred and forty",
    replies: [
      { by: 'sputter', text: "That is me in the front. I did not know that somebody was taking a picture. Hello. Beep." },
      { by: 'hayley', text: "I RAN those rings!! Best 280,000 km of my LIFE!!" },
      { by: 'gleeb', text: "WE SELL THAT GRAVEL. Ask for Bucket Of Saturn. The bucket is extra. The bucket is most of it." },
      { by: 'soup', text: "The rings are evidence in an ongoing case. Please stop reviewing them." }
    ] },
  { id: 'xb2', ago: 820, by: 'hollis', scene: 'diner', likes: 31000,
    text: "Slow night at the diner. Well, they're all slow. Pie's fresh, coffee's hot, booth 9 has been here since before Tuesday was invented. Solenne, hon, I'm saving you the window seat.",
    replies: [
      { by: 'solenne', text: "I can see the window seat from 93 million miles away. I look at it every day. 💛" },
      { by: 'zaz', text: "I went in for one coffee in 1998. The service is wonderful. Could somebody tell my supervisor?" }
    ] },
  { id: 'xb3', ago: 700, by: 'solenne', scene: 'eclipse', likes: 1820000,
    text: "People ask how a star and a black hole make it work. Honestly? He pulls me in, I light him up, and we never, ever talk about hugging.",
    replies: [
      { by: 'fenn', text: "Fenn: CRYING. Also Fenn: concerned about the hugging." },
      { by: 'jar', text: "From a physics point of view this relationship is a countdown. From where I'm floating it's the best thing on here." }
    ] },
  { id: 'xb4', ago: 380, by: 'wub', scene: 'rave', likes: 29000,
    text: "last night the moon we rave in collapsed again so we all got very small and kept going. best crowd ever. eleven thousand people on one tooth. vibrate accordingly",
    replies: [ { by: 'fib', text: "i was the tooth. nobody asked" } ] },
  { id: 'xb5', ago: 260, by: 'brock', scene: 'poster', likes: 17000,
    text: "My new movie is out! Captain Brock Versus the Moon! I play me, the moon plays itself, and only one of us learned the lines! Classic me." },
  { id: 'xb6', ago: 150, by: 'vanta', scene: 'void', likes: 41000,
    text: "Finished the Hendersons' void this morning. They had asked for \"something cosy\". I have given them forty light years of nothing and one chair, facing away. They wept. How quaint.",
    replies: [ { by: 'doug', text: "Too much depth." } ] }
];

// ---- the flight ---------------------------------------------------------------------------------
AM.SPACE.STORY.beats = [
  { at: 0.02, pa: "This is your captain, in most timelines. We have now left reality. Please keep your arms inside the app. All of them." },
  { at: 0.03, post: { id: 'xs_pudding1', by: 'edna', scene: 'pudding', likes: 6400,
    text: "Has anybody seen my Pudding? She is a cat. She is four-dimensional, so please check yesterday as well. She answers to Pudding, or she will have. Love, Edna #FindPudding",
    replies: [
      { by: 'wta', text: "All our drivers have been asked to look behind them, ahead of them and slightly before them." },
      { by: 'fib', text: "there is a cat in my vent. there is also a cat in my vent on thursday. same cat" },
      { by: 'jar', text: "Do not call her name three times. You will get three of her." }
    ] } },
  { at: 0.05, post: { id: 'xs_worm1', by: 'gorb', scene: 'wormkit', likes: 2100,
    text: "Day 1 of building a wormhole in the backyard. The kit says: some assembly, some disassembly, some assembly again in an order you won't like. My wife is asleep. Here we go.",
    replies: [ { by: 'jar', text: "This is how every one of my old universities ended." }, { by: 'gleeb', text: "WE SOLD HIM THAT KIT. We are NOT available for comment. We ARE available for more kits." } ] } },
  { at: 0.08, fx: 'gravity', post: { id: 'xs_rem1', by: 'overheard', likes: 9000,
    text: "Found a remote control down the back of the universe. 900 buttons, no labels. I'm going to press one. Hold on to something." } },
  { at: 0.10, post: { id: 'xs_fib1', by: 'fib', likes: 13000,
    text: "WHO TURNED OFF DOWN",
    replies: [
      { by: 'doug', text: "I didn't notice anything. Another win for two dimensions." },
      { by: 'edna', text: "My knitting is on the ceiling, dear. So am I. It is quite warm up here by the lamp. Love, Edna" }
    ] } },
  { at: 0.12, post: { id: 'xs_transit1', by: 'wta', scene: 'station', likes: 22000,
    text: "Service update: the 8:15 is delayed, because gravity left before it did. If you are currently on the ceiling, the ceiling is Platform 2. Thank you for floating with us.",
    replies: [ { by: 'thad', text: "I have a clone on every platform. Never wait for a train. Be the train." } ] } },
  { at: 0.15, post: { id: 'xs_rem2', by: 'overheard', likes: 74000,
    text: "Flicking through your channels. Oh, this one's good. A very hot celebrity, about 5,500 degrees, is being left on read by a very heavy man. Somebody should ask him what time it is.",
    replies: [
      { by: 'fenn', text: "Fenn: who could it be?? Also Fenn: there is only one woman on here who is 5,500 degrees." },
      { by: 'blorp', text: "yo leave them alone. also turn it up" }
    ] } },
  { at: 0.17, post: { id: 'xs_news1', by: 'gill', clip: 'news', likes: 33000,
    text: "BREAKING: Someone has the remote control for reality. Nobody knows who. More after the break. BREAKING: Someone has the remote control for reality.",
    replies: [ { by: 'soup', text: "The court orders whoever it is to put it back where they found it, and to stop pausing me mid-boil." } ] } },
  { at: 0.19, post: { id: 'xs_sol1', by: 'solenne', likes: 2100000,
    text: "Fine. It's about me. I texted Hollis \"good morning\" THREE YEARS ago. I can see him from here. He is wiping a counter. I am an actual star and I am sitting here checking my phone.",
    replies: [
      { by: 'hayley', text: "Three years is NOTHING, babe, I see my boyfriend every 76!! KEEP SHINING!!" },
      { by: 'edna', text: "Oh, sweetheart. I have been circling your light for sixty years and you have never once disappointed me. Love, Edna" },
      { by: 'thad', text: "I would never leave a star on read. I have a clone who does my replies, and he is devastated for you." }
    ] } },
  { at: 0.205, post: { id: 'xs_zib1', by: 'zib', likes: 21000,
    text: "no i do not have the remote. i held a remote once. rubbery buttons, cheap plastic, no sense of place. i'm a critic, i don't change things, i just make them feel bad" } },
  { at: 0.22, post: { id: 'xs_wub1', by: 'wub', likes: 38000,
    text: "everyone asking if i took the remote. i am a jellyfish. i have forty arms and no pockets. think about it. think about it to a beat" } },
  { at: 0.235, post: { id: 'xs_vanta1', by: 'vanta', likes: 39000,
    text: "I am told that I am a suspect. Darling, if I controlled reality, do you suppose there would be this much of it?" } },
  { at: 0.25, post: { id: 'xs_brock1', by: 'brock', likes: 26000,
    text: "Folks are asking if Captain Brock has the remote! If I had it, every single channel would be the one about me! Which reminds me, has anybody seen a channel about me?" } },
  { at: 0.28, dm: 'sol1' },
  { at: 0.30, post: { id: 'xs_worm2', by: 'gorb', likes: 3800,
    text: "Day 2 of the wormhole. It's open! It's about the size of a coin. I put my finger in and somebody shook it.",
    replies: [ { by: 'edna', text: "How polite! Love, Edna" }, { by: 'fib', text: "that was me. small world. small hole" } ] } },
  { at: 0.32, post: { id: 'xs_pudding2', by: 'edna', likes: 8200,
    text: "Pudding update. I put out a bowl of milk. It was already empty, and there was a thank you note, dated March. She is close. Or she was. Or she is going to be. Love, Edna",
    replies: [ { by: 'sputter', text: "I looked for her all night with my good camera. I found eleven storms and a very nice cloud. Beep." } ] } },
  { at: 0.34, post: { id: 'xs_rem3', by: 'overheard', likes: 118000, variant: 'decoy1',
    text: {
      zib: "Look what's on tonight. A famous critic once gave their own mother two moons out of five. She had asked for a hug.",
      wub: "Look what's on tonight. A famous DJ has been playing the same four minutes since 1997, and nobody has had the heart to say so.",
      vanta: "Look what's on tonight. A famous Countess, who fears nothing but beige, owns a mug that says LIVE LAUGH LOVE. It's orange.",
      brock: "Look what's on tonight. A famous hero saved us all from a giant meteor in 2009. Channel 12 has the footage of him parking it there."
    },
    replies: [ { by: 'blorp', text: "OHHHHH" }, { by: 'soup', text: "I'll allow it." } ] } },
  { at: 0.355, fx: 'kevin', shake: true, pa: "We're flying through a bit of someone else's Tuesday. Please hold on to your drinks, and to your name." },
  { at: 0.36, post: { id: 'xs_decoy1', by: '{decoy1}', likes: 42000, variant: 'decoy1',
    text: {
      zib: "i stand by the review. the hug was lukewarm and there was nowhere to park",
      wub: "it is not the same four minutes. it is one long four minutes. you would not understand. you have knees",
      vanta: "The mug was a gift. It lives in a box. The box lives in a dead star. We shall not speak of the mug again.",
      brock: "That meteor was parked legally! I had a permit! I have since punched the permit!"
    },
    replies: [ { by: 'jar', text: "This raises more questions than I have doctorates." }, { by: 'fenn', text: "Fenn: we support you! Also Fenn: we have screenshots." } ] } },
  { at: 0.366, post: { id: 'xs_kevin', by: 'thad', likes: 51000,
    text: "Quick question for my network. Who is Kevin, and why is he all fourteen of me?",
    replies: [ { by: 'gleeb', text: "NO KEVIN. It's on the SIGN." }, { by: 'fib', text: "i was kevin for a minute there. it was nice. he has a car" } ] } },
  { at: 0.38, post: { id: 'xs_news2', by: 'gill', likes: 51000,
    text: "BREAKING: Reality has now been changed twice. Experts say it could happen again at any oh look, a little castle. BREAKING: There's a little castle.",
    replies: [ { by: 'iris', text: "I saw all of it. I will not be taking questions." } ] } },
  { at: 0.40, post: { id: 'xs_game0', by: 'trip', scene: 'gravball', likes: 14000, pollId: 'game',
    text: "WELCOME TO GRAVBALL! Saturn Spinners! Kuiper Yetis! One ball, no down! My left mouth says Spinners! My right mouth says Yetis! My middle mouth is eating! WHO HAVE YOU GOT?",
    poll: ['Saturn Spinners', 'Kuiper Yetis'] } },
  { at: 0.43, post: { id: 'xs_sol2', by: 'solenne', likes: 1600000,
    text: "Update: he looked at his phone. He SMILED at his phone. That was in 2024. He is still smiling. What is he waiting for??",
    replies: [ { by: 'sputter', text: "I have been waiting for a beep since 1974. It is worth it. I think. Beep." } ] } },
  { at: 0.45, dm: 'rem1' },
  { at: 0.47, post: { id: 'xs_game1', by: 'trip', likes: 9000, live: true,
    text: "WE ARE LIVE! The ball has been thrown UP, and it is still going! The referee has gone to get it! He packed a lunch!" } },
  { at: 0.50, post: { id: 'xs_game2', by: 'trip', likes: 11000, live: true, variant: 'winner',
    text: {
      spinners: "SPINNERS SCORE! It's 47 to Fish! For anyone just joining us: yes, Fish is a number out here! No, it's not a high one!",
      yetis: "YETIS SCORE! It's Fish to 47! For anyone just joining us: Fish beats 47! It has always beaten 47! Read a book!"
    } } },
  { at: 0.52, post: { id: 'xs_worm3', by: 'gorb', likes: 5200,
    text: "Day 3 of the wormhole. It's as wide as a door now. A man came out, looked at my lawn, said \"oh no, this one\", and went back in.",
    replies: [ { by: 'zib', text: "he's right about the lawn" }, { by: 'thad', text: "Charge admission. Both ways." } ] } },
  { at: 0.53, post: { id: 'xs_game3', by: 'trip', likes: 15000, live: true, variant: 'winner',
    text: {
      spinners: "The Yetis have put their goalkeeper back in! He's been asleep since the anthem and he's still their best player! Spinners lead, 51 to Damp!",
      yetis: "The Spinners have spun themselves right into the floor! There was no floor! They MADE one! Yetis lead, Damp to 51!"
    } } },
  { at: 0.545, post: { id: 'xs_blorp_game', by: 'blorp', likes: 6000,
    text: "gravball is so easy i would be cracked at it. i would simply respawn under the ball. mom says i can't try out until i have legs" } },
  { at: 0.55, post: { id: 'xs_pudding3', by: 'edna', likes: 15000,
    text: "Somebody has sent me a photograph of Pudding sitting on my lap. I am wearing my blue cardigan. I do not own a blue cardigan. I have just been given a blue cardigan. Love, Edna",
    replies: [ { by: 'hayley', text: "PUT IT ON EDNA!!" }, { by: 'jar', text: "Do not put it on until we have done the math." }, { by: 'fib', text: "put it on put it on put it on" } ] } },
  { at: 0.565, fx: 'mono', post: { id: 'xs_rem4', by: 'overheard', likes: 142000,
    text: "Everyone is so sure I'm {decoy2Name}. Everyone is adorable. Let's see how you all look in 1954." } },
  { at: 0.57, post: { id: 'xs_game4', by: 'trip', likes: 13000, live: true, variant: 'winner',
    text: {
      spinners: "Halftime was an hour ago and it's happening AGAIN! The band is confused! The band is also a cloud! Spinners by three and a half ducks!",
      yetis: "Halftime was an hour ago and it's happening AGAIN! The band is confused! The band is also a cloud! Yetis by three and a half ducks!"
    } } },
  { at: 0.58, dm: 'sol2', when: f => f.posted },
  { at: 0.60, dm: 'hollis1' },
  { at: 0.61, post: { id: 'xs_game5', by: 'trip', scene: 'gravball', likes: 48000, variant: 'winner',
    text: {
      spinners: "IT'S OVER! THE SATURN SPINNERS WIN, 88 TO WEDNESDAY! My left mouth is SOBBING! My right mouth wants a recount! My middle mouth is STILL EATING!",
      yetis: "IT'S OVER! THE KUIPER YETIS WIN, WEDNESDAY TO 88! My right mouth is SINGING! My left mouth has left! My middle mouth is STILL EATING!"
    } } },
  { at: 0.615, post: { id: 'xs_game6', by: 'doug', likes: 7000, variant: 'winner',
    text: {
      spinners: "Spinning. Around what? An axis? In three dimensions? The Yetis were robbed and so was I.",
      yetis: "The Yetis won because they stand still, like decent people. The Spinners should try being flat."
    } } },
  { at: 0.62, post: { id: 'xs_diner_saved', by: 'gill', scene: 'diner', likes: 88000, when: f => f.posted,
    text: "BREAKING: There is a line outside the Event Horizon Diner after the owner's love letter appeared on a billboard, on a moon. Nobody has left yet. Nobody can. The pie is said to be excellent.",
    replies: [ { by: 'fenn', text: "Fenn: FOUR MINUTES. Also Fenn: he thinks it's been FOUR MINUTES." } ] } },
  { at: 0.63, post: { id: 'xs_doug_theory', by: 'doug', likes: 9000,
    text: "It's Judge Soup. Wake up. Soup has no hands. That is EXACTLY what somebody holding a remote would want you to notice.",
    replies: [ { by: 'soup', text: "Mr. Doug is in contempt. Mr. Doug is also in my way. Turn sideways, sir." } ] } },
  { at: 0.645, post: { id: 'xs_fib_clue', by: 'fib', likes: 24000, variant: 'culprit',
    text: {
      zib: "ok i was in the vents reading old posts (normal) and the remote ends every single one with 🔮. every. single. one. who else does that",
      wub: "ok i was in the vents reading old posts (normal) and the remote ends every single one with 🌀. every. single. one. who else does that",
      vanta: "ok i was in the vents reading old posts (normal) and the remote ends every single one with 🔮. every. single. one. who else does that",
      brock: "ok i was in the vents reading old posts (normal) and the remote ends every single one with 🌀. every. single. one. who else does that"
    },
    replies: [ { by: 'blorp', text: "bro is a detective" }, { by: 'hayley', text: "GOING BACK TO CHECK. AT A SPRINT!!" } ] } },
  { at: 0.66, post: { id: 'xs_jar_clue', by: 'jar', likes: 18000, variant: 'case',
    text: {
      lower: "I have studied the Remote's writing from inside my jar. It never uses a capital letter. Not one. Two of our four suspects are also too tired to press shift.",
      proper: "I have studied the Remote's writing from inside my jar. The capital letters are perfect. Two of our four suspects have never pressed shift in their lives, so it is not them."
    },
    replies: [ { by: 'iris', text: "I noticed in the first second. I was waiting to see how long you'd take." } ] } },
  { at: 0.68, post: { id: 'xs_poll', by: 'gill', likes: 64000, pollId: 'accuse',
    text: "VIEWER POLL: Who has the Remote? Vote now, before Gill forgets there's a poll. Who has the Remote?",
    poll: ['Zib Zaskar', 'DJ Wub-9', 'Countess Vanta', 'Captain Brock'] } },
  { at: 0.70, fx: 'sea', post: { id: 'xs_rem5', by: 'overheard', likes: 169000,
    text: "Oh good, a poll. You have a poll, and I have a button with a picture of a fish on it." } },
  { at: 0.74, post: { id: 'xs_pudding4', by: 'edna', scene: 'pudding', likes: 92000,
    text: "PUDDING IS HOME!! I put on the blue cardigan and sat down, and there she was, as if she had always been on my lap. She has. She brought a mouse from 1911. Thank you, everybody. Love, Edna #PuddingIsHome",
    replies: [ { by: 'sputter', text: "I am crying. It is mostly coolant. Beep." }, { by: 'soup', text: "Case dismissed. The cat may approach the bench." }, { by: 'gill', text: "BREAKING: Cat." } ] } },
  { at: 0.75, post: { id: 'xs_worm4', by: 'gorb', scene: 'wormafter', likes: 34000,
    text: "Day 4 of the wormhole. Good news: it works. Other news: so does everybody else's. There are five of me on the lawn. We agree on everything except whose lawn. Also a giant hand brought back my mower.",
    replies: [ { by: 'thad', text: "Welcome to scaling." }, { by: 'edna', text: "What nice manners that hand has. Love, Edna" }, { by: 'jar', text: "Do NOT lend it anything else." } ] } },
  { at: 0.78, post: { id: 'xs_rem6', by: 'overheard', likes: 195000, variant: 'culprit',
    text: {
      zib: "I've now watched all 900 channels. Weak plot, too many planets, no parking. Reality gets two moons out of five.",
      wub: "I've now watched all 900 channels, and I left the best one on loud. You'll feel it in your knees, if you have knees. Vibrate accordingly.",
      vanta: "I've now watched all 900 channels. So much colour. So many cushions. You all seem so attached to it. How quaint.",
      brock: "I've now watched all 900 channels, and I'm not in a single one of them! I went and stood in front of a camera to check! Classic me."
    },
    replies: [ { by: 'fib', text: "hang on" }, { by: 'fenn', text: "Fenn: HANG ON. Also Fenn: HANG ON." } ] } },
  { at: 0.795, post: { id: 'xs_blorp_gun', by: 'blorp', likes: 31000,
    text: "THE REMOTE JUST TALKED LIKE SOMEBODY. read it again. READ IT AGAIN. somebody on here says that ALL THE TIME" } },
  { at: 0.82, notify: { icon: 'mystery', text: "The batteries are nearly dead. Make your call: tap The Remote's profile and pick who you think has it." }, when: f => !f.accused },
  { at: 0.85, post: { id: 'xs_worm5', by: 'gorb', likes: 27000,
    text: "Wormhole update. We held a barbecue, all five of us. I told a joke and laughed five times. Best night of my lives. My wives want the lawn back by Sunday." } },
  { at: 0.86, fx: 'vhs', post: { id: 'xs_rem7', by: 'overheard', likes: 220000,
    text: "Batteries at two percent. I've taken them out and rolled them around in my hand. One last look at all of you before the screen goes.",
    replies: [ { by: 'sputter', text: "Please do not switch me off. I have a poem half done. Beep." }, { by: 'blorp', text: "FINAL BOSS MUSIC" } ] } },
  { at: 0.88, pa: "We have begun our descent into reality. Please return your seat, your guesses and any extra arms to the upright position.", chime: true, phase: 'descent' },
  { at: 0.90, post: { id: 'xs_news3', by: 'gill', likes: 97000,
    text: "BREAKING: The Remote will be found within minutes, says somebody. We go live to the back of the universe, where our reporter is lifting the cushions. BREAKING: Cushions." } },
  { at: 0.92, reveal: true, fx: 'disco', post: { id: 'xs_unmask', by: 'overheard', likes: 640000, variant: 'culprit',
    text: {
      zib: "Fine. It was me. Hello, it's Zib. I reviewed reality, it got two moons out of five, and for once in my life I thought I'd help. I made it worse. It's still two. The remote is in the fridge.",
      wub: "Ok so it was me. Hello, it's Wub. I sat on it in 2019, and every time I dance a whole dimension changes. I thought that was just how good my music was. Vibrate accordingly.",
      vanta: "Very well. It was I, Vanta. I only wished to turn the brightness down a little. Then I found the button for gravity, and one does so rarely laugh. How quaint, that it took you this long.",
      brock: "It was ME! Captain Brock! I thought it was my phone! I've been trying to call my mother for nine days! She's fine, she says she was black and white for a bit! Classic me."
    } } },
  { at: 0.925, post: { id: 'xs_news4', by: 'gill', likes: 310000, clip: 'news',
    text: "BREAKING: It was {culpritName}. Repeat, it was {culpritName}. This station has always said it was {culpritName}. Who is {culpritName}?" } },
  { at: 0.93, post: { id: 'xs_called', by: 'soup', likes: 125000, when: (f, ctx) => ctx.correct,
    text: "The court notes that @{handle} named {culpritName} {calledAgo} before anybody else. Let the record show it. Let the record have crackers." } },
  { at: 0.932, post: { id: 'xs_fib_end', by: 'fib', likes: 52000,
    text: "so nobody is going to ask what else was down the back of the universe with the remote. fine. good. don't ask. it's fine. he has a name now",
    replies: [ { by: 'edna', text: "Is he eating enough? Love, Edna" }, { by: 'jar', text: "WHAT has a name now" } ] } },
  { at: 0.95, post: { id: 'xs_end_sol', by: 'solenne', likes: 8800000, scene: 'eclipse', variant: 'ending',
    text: {
      orbit: "He wasn't ignoring me. Time is just slower where he is. So I'm moving in closer, and from now on we'll both be late for everything, together, until the end of time. I SAID YES. 💛 (Thank you @{handle}. You moved at exactly the right speed.)",
      billboard: "Somebody put our private life on a moon (still mad at you, @{handle}). But then I went down there, and he had my coffee waiting. He'd poured it three years ago. It was still hot. We're okay. We're so okay 💛",
      booth: "The whole galaxy knows how he feels about me. I read it on a billboard, like everybody else. It was beautiful. I just wish I'd heard it from him.",
      threeyears: "Turning my phone off for a while. I'm a star, I've got five billion years, I'll be fine. Be kind to whoever is waiting for you 💛"
    } } },
  { at: 0.96, post: { id: 'xs_end_hollis', by: 'hollis', likes: 410000, variant: 'ending',
    text: {
      orbit: "She walked in, sat down in the window seat and lit up the whole diner. Booth 9 needed sunglasses. I said \"long day?\" She said \"three years\". I said \"I'd have waited longer, hon.\"",
      billboard: "Line out the door, and my favorite customer in the window seat. I don't know who to thank. Well, I do. Pie's on the house, hon. It's been on the house since 1962.",
      booth: "Full house tonight. Every booth but one. Solenne, if you're reading this: the coffee's still hot. It'll always be still hot.",
      threeyears: "Just texted her back. Took me a minute to find the right words. She'll get it in about three years."
    } } },
  { at: 0.975, pa: "Welcome to {to}, and welcome back to reality. Please check around your seat for any belongings, limbs or alternate selves.", chime: true }
];

// ---- direct messages with choices ---------------------------------------------------------------
AM.SPACE.STORY.dms = {
  sol1: { with: 'solenne',
    messages: ["hi. sorry. you have a kind face. I can see it from here, I can see most things from here", "that post by the Remote. be honest. does everyone know it's about me and Hollis"],
    choices: [
      { label: "Honestly... yes", set: { heartHonest: true }, reply: ["ok. thank you for not lying to a star. people do. they squint and say I look great", "I'll be fine. I have five billion years to be fine 💛"] },
      { label: "Could be any star", reply: ["that's sweet. there are two hundred billion of us in this galaxy alone", "it's me though"] },
      { label: "Want me to find the Remote?", set: { detective: true }, reply: ["you would DO that? ok. you're my detective now. I'm shining a little extra on your side", "whoever it is, tell them to press the button that makes him text me"] }
    ] },

  rem1: { with: 'overheard',
    messages: ["Hello. You have a phone and a pulse. That puts you ahead of most of the people I watch.", "I found something on a channel nobody looks at. A private message, from a very heavy man. Post it and you'll be famous in six dimensions."],
    choices: [
      { label: "Show me 👀", set: { tookLeak: true }, reply: ["[screenshot]", "You didn't get this from me. You didn't get it from anybody. Time is flat."],
        next: [
          { label: "Post it", set: { posted: true }, reply: ["I knew I'd keep you on in the background."], action: 'postLeak' },
          { label: "Delete it", reply: ["How noble. How dull. The offer ends when you land."] }
        ] },
      { label: "Not my business", reply: ["Everything is somebody's channel. The offer ends when you land."] }
    ] },

  sol2: { with: 'solenne',
    messages: ["you posted his message. to everyone. I had to read it on a BILLBOARD. on a MOON", "four minutes. he thinks it's been four MINUTES"],
    choices: [
      { label: "I'm sorry", set: { apologized: true }, reply: ["I know. I can tell when somebody means it, I'm very bright", "there's a line outside his diner now. I don't know how to feel. warm, I suppose. I always feel warm"] },
      { label: "People deserved to know", reply: ["wow. that was cold. and I would know, I've met Pluto"], action: 'unfollow' }
    ] },

  hollis1: { with: 'hollis',
    messages: ["Evening. Or whenever you are. It's Hollis, from the diner. Sit down, if you've got the gravity.",
      "She thinks I don't answer her. I answer right away, hon. It just takes my text three years to climb out of here.",
      "You move at a normal speed. Could you tell her that? I haven't stopped thinking about her for the whole four minutes."],
    variants: [
      { when: f => f.posted, messages: ["Evening, hon. So everybody's read my draft. The truckers read it out loud. Twice, with voices.",
        "I'm not sore about it. We've got a line out the door, and that door only goes one way.",
        "But she saw it on a billboard before she heard it from me. Would you tell her I'm sorry? You move at a normal speed."] }
    ],
    choices: [
      { label: "I'll tell her", set: { relayed: true }, reply: ["Thank you, hon. There's a slice of pie here with your name on it. It'll keep."], action: 'relay' },
      { label: "Stay out of it", reply: ["Fair enough. Mind the door on your way out. I'm kidding. Nobody gets out."] }
    ] }
};

AM.SPACE.STORY.relay = {
  plain: { you: "Hollis asked me to tell you: he always answers right away. Time is just slower where he is. For him it's been four minutes.",
    them: ["...four minutes?", "so he's been thinking about me for his ENTIRE four minutes", "excuse me. I'm about to do something very bright 💛"] },
  posted: { you: "Hollis asked me to tell you he's sorry you read it on a billboard first. He was still looking for the right words.",
    them: ["...ok", "I'm still mad at you. but thank you for saying it at a normal speed", "I'm going over there"] }
};
AM.SPACE.STORY.act = { heart: 'solenne', leakPost: 'xs_diner_saved', leakDm: 'sol2', leakDmAt: 0.58 };
AM.SPACE.STORY.leak = {
  from: 'Hollis (draft, not sent)',
  text: "it's been four minutes here and three years there. how do I tell a star that I'm going to be late for everything, forever, but I'm on my way",
  caption: "someone sent me this... so THAT'S why he never texts her back??"
};

AM.SPACE.STORY.endings = {
  orbit: { title: 'In orbit', scene: 'eclipse', blurb: "You kept the message private and told Solenne the truth. She moved in closer, and their clocks almost match now." },
  billboard: { title: 'Famous and slightly furious', scene: 'diner', blurb: "Your post filled the diner and your message brought her there. Solenne is still a little mad at you, at the speed of light." },
  booth: { title: 'Full house, empty booth', scene: 'diner', blurb: "Your post filled the diner, but Solenne read how he feels on a billboard instead of hearing it from him." },
  threeyears: { title: 'See you in three years', scene: 'galaxy', blurb: "You stayed out of it. Hollis has just texted her back. It should arrive in about three years." }
};
AM.SPACE.STORY.endingKey = f => (f.relayed ? (f.posted ? 'billboard' : 'orbit') : (f.posted ? 'booth' : 'threeyears'));
AM.SPACE.STORY.endingLabel = 'Solenne and Hollis';
AM.SPACE.STORY.recapChips = (f, sent, winner, open) => {
  const out = [], waiting = (open || {}).rem1;
  if (f.detective) out.push("Solenne's detective"); else if (f.heartHonest) out.push('Told a star the truth');
  if (sent.rem1) out.push(f.posted ? 'Put a love letter on a moon' : f.tookLeak ? (waiting ? 'Sat on the love letter' : 'Read it, deleted it')
    : waiting ? 'Left the Remote on read' : 'Turned the Remote down');
  if (sent.hollis1) out.push(f.relayed ? "Carried Hollis's message" : 'Stayed out of it');
  out.push('Pudding was home all along');
  return out;
};

// How each suspect answers when you message them about the Remote (the engine adds their typing, so these are clues too).
AM.SPACE.STORY.suspectDm = {
  zib: ["if i had the remote i would have skipped this conversation", "i can barely be bothered with one reality. why would i want 900", "accused of having power. flattering. three moons out of five, my highest"],
  wub: ["bro i don't have thumbs. i don't have fingers. i barely have an outline", "i lost my own headphones and i'm WEARING them. you think i could keep a remote", "all i have is bass and one sock and the sock isn't mine"],
  vanta: ["A remote control. In my home. On what, a coffee table? I would sooner own a coffee table.", "I decorate the void, darling. I do not channel surf through it.", "You may search the void. It is forty light years wide and there is one chair in it."],
  brock: ["Me? I can't even work my microwave! It's been 88:88 in here for a decade!", "Heroes don't use remotes! We get up and punch the television!", "Look me in the eyes! Not that one, that's the show eye!"]
};
AM.SPACE.STORY.overheardDm = ["I'd tell you, but then I'd have to change the channel.", "Warm. Now cold. Now it's raining. See? Fun.", "You're on Channel 611, by the way. Good show. Slow start.", "Keep guessing. I've got you on in the background.", "There's a button here with your face on it. I haven't pressed it."];
AM.SPACE.STORY.overheardReplies = ["I heard that. I've got you on loud.", "Interesting. Rewinding.", "Careful. I have a mute button.", "Ooh, a theory. Let me get a snack.", "I'll put this on in the background."];
AM.SPACE.STORY.overheardRetired = ["The batteries are dead. I'm just a person holding some plastic now.", "It's over. I've gone back to pressing things that don't do anything.", "You found me. I miss the fish button."];

AM.SPACE.STORY.trends = [
  { tag: 'WhoHasTheRemote', from: 0.08, to: 0.93, base: 40000, grow: 1800000 },
  { tag: 'ItWas{culpritName}', from: 0.925, base: 600000, grow: 900000 },
  { tag: 'WeAreAllKevin', from: 0.355, to: 0.6, base: 88000, grow: 40000 },
  { tag: 'FindPudding', from: 0.03, to: 0.74, base: 3000, grow: 90000 },
  { tag: 'PuddingIsHome', from: 0.74, base: 120000, grow: 300000 },
  { tag: 'SpinnersVsYetis', from: 0.40, to: 0.70, base: 60000, grow: 400000 },
  { tag: 'GorbsWormhole', from: 0.30, base: 2000, grow: 150000 },
  { tag: 'ThreeYearsOnRead', from: 0.19, to: 0.95, base: 210000, grow: 300000 },
  { tag: 'FourMinutes', from: 0.62, base: 90000, grow: 600000, when: f => f.posted },
  { tag: 'IsItTuesday', from: 0, base: 21000, grow: 30000 },
  { tag: 'SoupIsTheLaw', from: 0, base: 9000, grow: 25000 },
  { tag: 'TheMoonIsClosed', from: 0, base: 15000, grow: 12000 }
];
AM.SPACE.STORY.trendQ = { WhoHasTheRemote: 'remote', WeAreAllKevin: 'kevin', FindPudding: 'pudding', PuddingIsHome: 'pudding', SpinnersVsYetis: 'spinners|yetis',
  GorbsWormhole: 'wormhole', ThreeYearsOnRead: 'solenne|hollis', FourMinutes: 'four minutes', IsItTuesday: 'tuesday', SoupIsTheLaw: 'soup', TheMoonIsClosed: 'moon' };

// ---- world settings the engine reads ------------------------------------------------------------
AM.SPACE.STORY.world = {
  name: 'the Elsewhere',
  mysteryTitle: 'Who has the Remote?',
  mysteryIntro: 'Four people everyone suspects. The Remote types exactly like one of them, so read their posts to the very end, then make your call before the batteries run out.',
  mysteryRx: '\\bremote\\b(?! (work|job))|batteries|who has it|channel (changer|hopper)|changed the channel|clicker|unmask|detective|suspect',
  interests: ['weird', 'food', 'music', 'sports', 'pets', 'travel', 'fashion', 'gaming', 'science', 'business', 'art', 'fitness'],
  tiers: { nobody: { label: 'Speck' }, rising: { label: 'Comet' }, famous: { label: 'Supernova' } },
  was: '{who} had the Remote', unmasked: 'The Remote is found',
  learnHost: 'jar', learnLead: 'Suspiciously true: ', learnCat: 'space',
  startRegular: 'Harbor City. A whole town of neighbors, gossip and one lost dog. Gravity included.',
  startSpace: 'Every dimension at once. Someone has the remote, and they keep pressing buttons.',
  fxBack: ["You found the other button. I'm impressed.", "Rude. I was watching that.", "Fine. Back to your usual reality.", "I'll remember this."]
};
AM.SPACE.STORY.roles = { zib: 'Planet critic', wub: 'Jellyfish DJ', vanta: 'Decorates the void', brock: 'Washed-up hero' };
AM.SPACE.STORY.noReply = ['overheard', 'solenne', 'hollis'];
AM.SPACE.STORY.welcome = [
  { who: 'zaz', text: "Welcome aboard, {name}! I'm Zaz, your flight attendant in every dimension. I'd shake your hand, but I'm holding snacks in three of mine and somebody else's baby in the fourth." },
  { who: 'zaz', text: "Post something! Everyone out here is dying to meet you. A few are already dead and still very keen. And if things start floating, that's not us. Somebody has the Remote." },
  { who: 'zaz', text: "Oh, and tap the little TV at the bottom. That's the channels. All of them. And if somebody posts in squiggles, that's Wherish: tap Translate. It's right most of the time." }
];
AM.SPACE.STORY.game = { teams: ['spinners', 'yetis'], names: { spinners: 'Spinners', yetis: 'Yetis' }, closesAt: 0.47, post: 'xs_game5' };
