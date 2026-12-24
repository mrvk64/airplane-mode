// Airplane Mode: everything that's on in the Elsewhere. space-ui.js plays it: a film (site/space/c_<name>.mp4) or a
// still, with one of the scripts as captions underneath, read aloud if the player turns voices on.
// A line is a string or [speaker, line]; words in [square brackets] are shown but never spoken.
// `gag` is the extra on the screen: a verdict, a contest, a vote, a counter. `no` is the number to type on the keypad.
window.AM = window.AM || {};
AM.SPACE = AM.SPACE || {};

AM.SPACE.CHANNELS = [
  // ---- the shows ----
  { id: 'news', no: 1, name: 'Elsewhere Tonight', sub: 'The news, read by a goldfish', film: 'news', opener: true, bg: '#06143C', color: '#5CE1FF', voice: { pitch: 1.25, rate: 1.05 },
    ticker: ['SPINNERS 47, YETIS FISH', 'TUESDAY CANCELLED, THEN UNCANCELLED', 'LOCAL MOON CLOSED FOR CLEANING', 'MAN WINS ARGUMENT WITH SELF, DEMANDS REMATCH', 'GRAVITY IS FINE, SAYS PERSON ON CEILING', 'CROUTON DENIES EVERYTHING', 'KEVIN STILL AT LARGE'],
    scripts: [
      [['Gill', "Good evening. I'm Gill. Our top story tonight."], ['Gill', "Somebody has stolen... oh! A little castle!"], ['Gill', "[swims around the castle]"], ['Gill', "Good evening. I'm Gill. Our top story tonight."], ['Gill', "Has anybody ever told you that you've got a lovely castle?"]],
      [['Gill', "Scientists have confirmed that a goldfish's memory lasts nine seconds."], ['Gill', "Scientists have confirmed..."], ['Gill', "Hello! I'm Gill! It's my first day!"], ['A voice in his ear', "Gill, you've worked here for eleven years."], ['Gill', "Eleven years! What a career! I wonder what I did."]],
      [['Gill', "And now over to our reporter at the scene. Gill?"], ['Gill', "Thank you, Gill. I'm at the scene. It's a desk."], ['Gill', "There's a castle. Police don't know who put the castle here."], ['Gill', "Back to you, Gill."], ['Gill', "Thank you, Gill. Terrifying stuff."]],
      [['Gill', "Who has the Remote? We asked all four suspects."], ['Gill', "The critic gave the question two moons out of five."], ['Gill', "The jellyfish told us to vibrate accordingly. The Countess said \"how quaint\"."], ['Gill', "The Captain said \"classic me\", and then he said no."], ['Gill', "So we're no closer. Closer to what? Good evening! I'm Gill!"]],
      [['Gill', "Traffic. There's a nine year delay on the ring road around Saturn."], ['Gill', "It's a ring. Nobody has told the drivers."], ['Gill', "Weather: outside. Sports: somebody won."], ['Gill', "And finally tonight, the cat who can play the... water. I'm in WATER!"]]
    ] },
  { id: 'tuesday', no: 2, name: 'Is It Tuesday?', sub: 'The show that checks', film: 'tuesday', bg: '#0B0A2C', color: '#FFD166', voice: { pitch: 0.7, rate: 0.92 }, gag: { type: 'tuesday' },
    scripts: [
      [['The Clock', "Welcome to Is It Tuesday. I'm a clock."], ['The Clock', "Tonight, as every night, there's only one question."], ['The Clock', "[the tension is unbearable]"], ['The Clock', "Let's go to the big board."], ['The Clock', "And there it is. We'll be back tomorrow, with the exact same question."]],
      [['The Clock', "We have a caller. You're on the air."], ['Caller', "Hi. Long-time listener. Is it Tuesday?"], ['The Clock', "Sir, that's the show."], ['Caller', "I've been in here since Tuesday."], ['The Clock', "Which Tuesday, sir?"], ['Caller', "...It was raining."]],
      [['The Clock', "People say, \"why not just look at a calendar?\""], ['The Clock', "People don't understand television."], ['The Clock', "My father was a calendar."], ['The Clock', "They tore him up. One page at a time."], ['The Clock', "Anyway! Is it Tuesday?"]],
      [['The Clock', "Season nine. They said we'd never find anything new to say."], ['The Clock', "And we haven't."], ['The Clock', "But the ratings on Tuesdays are incredible."]]
    ] },
  { id: 'cooking', no: 8, name: 'Cooking Near a Black Hole', sub: 'Dinner in 20 minutes, or 6 years', film: 'cooking', bg: '#0E4A4A', color: '#FF9A5A', voice: { pitch: 1.2, rate: 1.1 },
    scripts: [
      [['Chef Octo', "Today we're making a light omelette. Take your salt."], ['Chef Octo', "The salt has left."], ['Chef Octo', "That's alright! Add pepper, if you can catch it."], ['Chef Octo', "Now fold the egg gently toward the black hole. It's going there anyway."]],
      [['Chef Octo', "First, preheat your oven for twenty minutes."], ['Chef Octo', "That's six years for everybody watching at home."], ['Chef Octo', "Hello to our new viewers! And hello to your children!"], ['Chef Octo', "And it's done. It's done. It's done. It'll be saying that for a while."]],
      [['Chef Octo', "A viewer writes, \"Chef, my spaghetti's too short.\""], ['Chef Octo', "Hold on to one end. Let the other end look at the hole."], ['Chef Octo', "There. Forty light years of spaghetti."], ['Chef Octo', "Serves one."]],
      [['Chef Octo', "Never turn your back on a black hole."], ['Chef Octo', "I had eight arms when this show started."], ['Chef Octo', "[counts]"], ['Chef Octo', "I've still got eight. I'm only saying that it LOOKS at them."]],
      [['Chef Octo', "And for dessert: nothing."], ['Chef Octo', "It ate the dessert. It ate the table. It ate my sister's wedding."], ['Chef Octo', "Not the cake. The wedding. Lovely people."], ['Chef Octo', "Next week: soup! From much further away!"]]
    ] },
  { id: 'gleeb', no: 42, name: 'Moon Blowout', sub: "Gleeb's Discount Everything", film: 'gleeb', bg: '#7A0F3C', color: '#FFE27A', voice: { pitch: 0.75, rate: 1.4 },
    scripts: [
      [['Gleeb', "MOONS! MOONS! I'M GLEEB, AND I HAVE TOO MANY MOONS!"], ['Gleeb', "WHY? I BOUGHT THEM AT NIGHT! I COULD ONLY SEE HALF!"], ['Gleeb', "NINE DOLLARS! USED ONCE! LIGHTLY HOWLED AT!"], ['Gleeb', "MY WIFE SAYS IT'S HER OR THE MOONS!"], ['Gleeb', "COME ON DOWN! I'M VERY LONELY!"]],
      [['Gleeb', "IS YOUR MOON OLD? IS YOUR MOON DUSTY?"], ['Gleeb', "THAT'S NORMAL! THAT'S A MOON! BUY ANOTHER ONE!"], ['Gleeb', "THREE MOONS FOR THE PRICE OF FOUR!"], ['Gleeb', "DO THE MATH! DON'T DO THE MATH!"], ['Gleeb', "NO REFUNDS! NO QUESTIONS! NO KEVIN!"]],
      [['Gleeb', "EVERYTHING MUST GO! NOT BECAUSE OF A SALE!"], ['Gleeb', "SOMETHING'S COMING! IT WANTS THE BUILDING!"], ['Gleeb', "TAKE A MOON! TAKE THE REGISTER! TAKE MY NEPHEW!"], ['Gleeb', "IT'S AT THE DOOR! IT'S VERY POLITE!"], ['Gleeb', "FREE SPOON WITH EVERY MOON!"]],
      [['Gleeb', "PEOPLE ASK ME, \"GLEEB, IS THIS MOON STOLEN?\""], ['Gleeb', "IS THE TIDE STOLEN? IS A HOWL STOLEN?"], ['Gleeb', "YES! AND SO'S THE MOON! THAT'S WHY IT'S NINE DOLLARS!"]]
    ] },
  { id: 'hat', no: 63, name: 'A Hat For Your Other Hat', sub: 'Order now. Your hat is cold', film: 'hat', bg: '#3A0B6E', color: '#FFB04F', voice: { pitch: 0.95, rate: 1 },
    scripts: [
      ["You've got a hat.", "But does your hat have a hat?", "Introducing: A Hat For Your Other Hat.", "Now your hat will never be cold, or alone, or staring at you.", "Also available: a hat for that one.", "[the top hat is a snail]"],
      ["Nine out of ten hats are bareheaded.", "The tenth is a doctor.", "Give your hat the gift of hat.", "Warning: do not arrange the hats in a circle.", "[they've arranged themselves in a circle]"],
      ["They said he'd never amount to anything.", "Now he's eleven hats tall.", "He can't get through doors. He doesn't need doors.", "He has hats.", "A Hat For Your Other Hat. You'll see."]
    ] },
  { id: 'sputter', no: 74, name: 'Little Sputter Live', sub: 'One satellite, doing his best', film: 'sputter', bg: '#050A24', color: '#8FB8F0', voice: { pitch: 1.5, rate: 0.85 }, gag: { type: 'meter', label: 'Watching right now', from: 1, per: 0.12, dp: 0 },
    scripts: [
      [['Sputter', "Hello. This is my show. It is mostly me, going around."], ['Sputter', "There is a small light on, down there. I think it is you."], ['Sputter', "I like to pretend that you left it on for me."], ['Sputter', "[beep]"]],
      [['Sputter', "Tonight I will read a poem."], ['Sputter', "I go around. I go around. I go around."], ['Sputter', "That is the whole poem. It is about my life."], ['Sputter', "Thank you. Thank you. That was the wind. There is no wind. Thank you anyway."]],
      [['Sputter', "Somebody asked me if it gets lonely up here."], ['Sputter', "I have four oceans, sixty-one storms and a cloud called Susan."], ['Sputter', "And now you."], ['Sputter', "I am going to need a longer list. Beep."]],
      [['Sputter', "I was meant to come home after three months."], ['Sputter', "Nobody pressed the button."], ['Sputter', "That is alright. I would have missed all of this."], ['Sputter', "Look. That is somebody's birthday. See the little lights?"]]
    ] },
  { id: 'soup', no: 117, name: 'Judge Soup', sub: 'The People versus a Crouton', film: 'soup', bg: '#2A1408', color: '#FFC24F', voice: { pitch: 0.55, rate: 0.95 },
    gag: { type: 'vote', q: 'Is the crouton guilty?', opts: ['Guilty', 'Guilty, with butter', 'Let him float'], after: ['The crouton has been sentenced to ten minutes in the judge.', 'The jury has asked for seconds.', 'He floats free tonight. The gallery is in tears.'] },
    scripts: [
      [['Judge Soup', "Court is in session. I'm soup."], ['Judge Soup', "Crouton, you are accused of floating with intent."], ['Crouton', "I was dropped, your honor."], ['Judge Soup', "THAT'S WHAT THEY ALL SAY. Were you crunchy on the night in question?"], ['Crouton', "...At first."], ['Judge Soup', "[the gallery gasps]"]],
      [['Judge Soup', "The prosecution may present the spoon."], ['Judge Soup', "NOT THAT CLOSE."], ['Judge Soup', "Let the record show that I flinched."], ['Crouton', "Your honor, aren't you a little biased?"], ['Judge Soup', "I'm a little lentil."]],
      [['Judge Soup', "Any last words?"], ['Crouton', "I was bread once. I had a family. We were a loaf."], ['Judge Soup', "[a long silence]"], ['Judge Soup', "I was a carrot."], ['Judge Soup', "Ten minute recess. Nobody look at me."]],
      [['Judge Soup', "Who brought crackers into my courtroom?"], ['Crouton', "That's my cousin."], ['Judge Soup', "He's in contempt! He's also in me! How did he get in me?"], ['Judge Soup', "BAILIFF!"]]
    ] },
  { id: 'house', no: 211, name: 'House Hunts You', sub: 'This week: a three-bedroom with legs', film: 'house', bg: '#070B2A', color: '#FF8A7A', voice: { pitch: 0.95, rate: 1 },
    scripts: [
      ["This charming three-bedroom has spotted a young couple.", "They love the light. They love the garden.", "They haven't noticed the teeth.", "And it's moving in. That's not an expression.", "[a door closes, very softly]"],
      ["Most people spend years looking for the right house.", "This one has spent years looking for you.", "It knows your budget.", "It knows that you like an open kitchen.", "It's wide open."],
      ["Let's see what our house has picked!", "House hunter's choice number one: a man with a boat.", "Number two: two dentists.", "Number three: {name}, in seat {seat}.", "It loves your energy, and it'll see you at the gate."],
      ["What do we do when a house compliments us?", "We say \"thank you\", and we walk away slowly.", "Never run.", "They love a hallway."]
    ] },
  { id: 'whale', no: 300, name: 'Slow TV: Whale', sub: 'Live since 1974. No spoilers', film: 'whale', bg: '#3A1A5E', color: '#FF9AC0', voice: { pitch: 0.65, rate: 0.75 }, gag: { type: 'meter', label: 'Minutes of whale so far', from: 27331204, per: 0.6, dp: 0 },
    scripts: [
      ["This is a whale.", "[a long pause]", "It's still a whale.", "[a longer pause]", "Beautiful."],
      ["In 1991, the whale turned slightly to the left.", "People still talk about it.", "Many of them met that night.", "My wife was one of them.", "[the whale continues]"],
      ["If you've just joined us, nothing has happened.", "If you've been here since the beginning, thank you.", "Please call your family."],
      ["There's a calf behind her. He's learning.", "He asked her how far the sky goes.", "She said, \"a bit further\".", "She always says that."]
    ] },
  { id: 'sitting', no: 330, name: 'Extreme Sitting', sub: 'The semifinals', film: 'sitting', bg: '#6E1F5A', color: '#B6F04A', voice: { pitch: 0.95, rate: 1.3 },
    scripts: [
      [['Left mouth', "AND HE'S SITTING! LOOK AT HIM SIT!"], ['Right mouth', "That's not a sit! That's a LEAN!"], ['Left mouth', "The judges are looking at his KNEES!"], ['Right mouth', "He hasn't GOT knees!"], ['Left mouth', "THEN IT'S PERFECT! TEN! TEN! TEN!"]],
      [['Left mouth', "Four years of training, all for this moment."], ['Right mouth', "What did he train?"], ['Left mouth', "This."], ['Right mouth', "[a hush falls over the crowd]"], ['Left mouth', "He's thinking about getting up."], ['Right mouth', "DON'T DO IT, SON!"]],
      [['Left mouth', "A bit of wind now. This is the real test."], ['Right mouth', "His flower moved! HIS FLOWER MOVED!"], ['Left mouth', "That's a point off!"], ['Right mouth', "THAT'S A POINT ON! IT WAS GORGEOUS!"]],
      [['Left mouth', "His coach says that he sat through his own birthday."], ['Right mouth', "And his wedding!"], ['Left mouth', "And now, for the first time ever, he'll try it without a chair."], ['Right mouth', "There was never a chair."], ['Left mouth', "[weeping]"]]
    ] },
  { id: 'pottery', no: 404, name: 'Throwing Planets', sub: 'Pottery for beginners and gods', film: 'pottery', bg: '#5A3420', color: '#7FD8FF', voice: { pitch: 1.05, rate: 0.85 },
    scripts: [
      [['The Potter', "Center your clay. Breathe."], ['The Potter', "Wet your hands. That's your ocean."], ['The Potter', "Press gently with the thumb, and... that's a crater. It's fine. People like a crater."], ['The Potter', "Now the tricky bit: the people."], ['The Potter', "I make them small. That way they never ask for anything big."]],
      [['The Potter', "Mine's wobbling. That's alright."], ['The Potter', "A little wobble gives you seasons."], ['The Potter', "Too much wobble gives you disco."], ['The Potter', "[the planet does disco]"]],
      [['The Potter', "This one's cracked. We don't throw it away."], ['The Potter', "We put a river in it."], ['The Potter', "That's the whole secret, really."]],
      [['The Potter', "Glaze next. Everybody wants blue."], ['The Potter', "I did a plain gray one once. They called it Mercury. I hear that it's doing very well."], ['The Potter', "Now into the kiln for four billion years."], ['The Potter', "And don't open the door to look."]]
    ] },
  { id: 'ride', no: 555, name: 'The 8:15 to Last Week', sub: 'Front row. All tunnel, no brakes', film: 'ride', bg: '#2A0A4E', color: '#FF6FE0', voice: { pitch: 0.8, rate: 0.95 }, gag: { type: 'meter', label: 'Local time', from: 29700, to: 0, per: -7, time: true },
    scripts: [
      [['The Driver', "This is the 8:15 to Last Week, calling at Yesterday, The Day Before, and That Thing You Said."], ['The Driver', "Passengers for That Thing You Said, please have your apology ready."], ['The Driver', "The doors will open on the left. They opened on the left."], ['The Driver', "Mind the gap. The gap is 1997."]],
      [['The Driver', "If you see yourself on the other track, do not wave."], ['The Driver', "You'll get home and wonder who that was."], ['The Driver', "It was you. You looked tired."], ['The Driver', "[the tunnel hums]"]],
      [['The Driver', "We're now passing through a Wednesday."], ['The Driver', "Nothing to see. It's a Wednesday."], ['The Driver', "On your right, somebody's first kiss. Eyes front, please."]],
      [['The Driver', "This train is running eleven minutes early, and we're sorry."], ['The Driver', "It's also running nine years late, and we're used to it."], ['The Driver', "Sandwiches are in the last carriage. They were good yesterday."], ['The Driver', "We'll be there soon."]]
    ] },
  { id: 'goodnight', no: 777, name: 'Goodnight, Planet', sub: 'Bedtime for small worlds', film: 'goodnight', bg: '#120A3E', color: '#C9B0FF', voice: { pitch: 0.8, rate: 0.75 },
    scripts: [
      ["Goodnight, little moon. Goodnight, little rings.", "Goodnight to the man who lives on your north side.", "He's been up all night. He has a lighthouse.", "Goodnight, lighthouse."],
      [['Small Planet', "Is the dark real?"], ['Narrator', "Yes."], ['Small Planet', "Is it big?"], ['Narrator', "Yes."], ['Small Planet', "Is it scary?"], ['Narrator', "It's scared of you. You've got a night-light."]],
      [['Small Planet', "One more story."], ['Narrator', "Once, there was nothing."], ['Small Planet', "And then?"], ['Narrator', "And then it was very, very loud."], ['Small Planet', "And then me?"], ['Narrator', "Nine billion years later, then you. We'd been looking forward to it the whole time."]],
      ["Tuck in your oceans. Turn down your volcanoes.", "If you hear something under the bed, that's only the rest of the universe.", "It isn't allowed on the bed.", "[snoring, at a very low frequency]"]
    ] },
  { id: 'aerobics', no: 880, name: 'Astro-Aerobics', sub: 'With Hayley Comet', film: 'aerobics', bg: '#2A0A5E', color: '#FF7AC8', voice: { pitch: 1.4, rate: 1.35 }, gag: { type: 'meter', label: 'Burned just by watching', from: 0, per: 0.9, dp: 1, unit: ' cal' },
    scripts: [
      [['Hayley', "AND STEP! AND STEP! AND ORBIT!"], ['Hayley', "FEEL THAT? THAT'S YOUR CORE! IT'S MOLTEN!"], ['Hayley', "NOW LIFT THAT TAIL! NO TAIL? BORROW ONE!"], ['Hayley', "TEN MORE! NINE MORE! TWELVE MORE! I CAN'T COUNT! KEEP GOING!"]],
      [['Hayley', "YOU THERE! ON THE PLANE! I SEE YOU!"], ['Hayley', "ROLL THOSE SHOULDERS! CIRCLE THOSE ANKLES!"], ['Hayley', "THAT ONE'S REAL! IT'S GOOD FOR YOU UP THERE!"], ['Hayley', "NOW DO IT AGAIN, AND SMILE AT A STRANGER!"]],
      [['Hayley', "CUBO'S DOING GREAT! CUBO, BEND YOUR KNEES!"], ['Cubo', "I HAVE NO KNEES."], ['Hayley', "THEN BEND YOUR DREAMS!"], ['Cubo', "[bends dreams]"], ['Hayley', "LOOK AT HIM GO!"]],
      [['Hayley', "PEOPLE SAY, \"HAYLEY, YOU'RE MOSTLY ICE.\""], ['Hayley', "AND I SAY, SO'S A SMOOTHIE!"], ['Hayley', "AND NOBODY TELLS A SMOOTHIE THAT IT CAN'T RUN!"], ['Hayley', "AND STEP!"]]
    ] },
  { id: 'eye', no: 999, name: 'Staring Contest', sub: 'Undefeated since 1883', film: 'eye', bg: '#0B4A44', color: '#7FF0D0', voice: { pitch: 0.5, rate: 0.72 },
    gag: { type: 'stare', rival: 'Iris', time: '143 years', hint: "Don't touch the screen. Touching is blinking.", lose: ['You blinked.', 'That was a blink.', 'Iris saw that.', 'So close. Not really.'] },
    scripts: [
      [['Iris', "You may begin."], ['Iris', "You're doing well. Most people are crying by now."], ['Iris', "I can see your whole life. The middle is very good."], ['Iris', "Your eyes are dry. I can hear them."]],
      [['Iris', "The last challenger was a mountain."], ['Iris', "It held out for eleven thousand years."], ['Iris', "Then a bird sat down on it, and it smiled."], ['Iris', "I don't smile. I haven't got the parts."]],
      [['Iris', "You want to look away. Everybody does."], ['Iris', "It's only an eye."], ['Iris', "It's only a very large, very wet eye."], ['Iris', "And it's only looking at you, {name}."]],
      [['Iris', "I blinked once. In 1883."], ['Iris', "The tide is still sorting itself out."], ['Iris', "Take your time."]]
    ] },
  { id: 'doug', no: 22, label: '2D', name: 'The Flat Doug Show', sub: 'The one-sided talk show', film: 'doug', bg: '#5E0A1E', color: '#5CE1D0', voice: { pitch: 0.9, rate: 1.05 },
    scripts: [
      [['Flat Doug', "Welcome back to the show. I never left. I was sideways."], ['Flat Doug', "My guest tonight is Depth."], ['Flat Doug', "Depth, you've ruined everything. Discuss."], ['Depth', "[says nothing, for quite a long way]"], ['Flat Doug', "Typical."]],
      [['Flat Doug', "[applause]"], ['Flat Doug', "Thank you. That sign does a lot of the work."], ['Flat Doug', "People ask me, \"Doug, what's behind you?\""], ['Flat Doug', "Nothing. There's NOTHING behind me. Stop ASKING."], ['Flat Doug', "We'll be right back."]],
      [['Flat Doug', "Time for the viewer mail. I'm also mail."], ['Flat Doug', "\"Dear Doug, what's your best angle?\""], ['Flat Doug', "Dear Sandra. Zero degrees."]],
      [['Flat Doug', "I went to the doctor. He said, \"turn around\"."], ['Flat Doug', "I said, \"make me\"."], ['Flat Doug', "He did."], ['Flat Doug', "I was gone for a week."]]
    ] },
  // Slips in between two channels once the story is well under way: whoever has the Remote gives themself away a little.
  { id: 'remote', no: 0, label: '???', hidden: true, name: 'The channel in between', sub: "You weren't supposed to find this", film: 'remote', bg: '#141028', color: '#FF6FA0', voice: { pitch: 0.7, rate: 0.95 },
    scripts: [["You weren't supposed to find this one.", "[click]"]] },

  // ---- true things, in between ----
  { id: 'true', no: 100, kind: 'true', name: 'Suspiciously True', sub: 'Real facts. We checked. It made us nervous', scenes: ['nebula', 'galaxy', 'giant', 'singularity', 'rings'], bg: '#060818', color: '#B6F04A', voice: { pitch: 1, rate: 0.95 },
    scripts: [["This one's real.", "We checked."]] },

  // ---- the adverts ----
  { id: 'a_spoon', no: 118, kind: 'ad', name: 'Everything Spoon', sub: "It's a fork", scene: 'spoon', bg: '#1A0A24', color: '#FFD166', voice: { pitch: 0.8, rate: 0.95 },
    scripts: [["Is it a fork? Is it a spoon?", "Stop asking.", "Everything Spoon. It eats soup. Slowly. In sadness.", "Order now, and we'll throw in a knife called Gary."], ["Our competitors make spoons that look like spoons.", "Cowards.", "Everything Spoon. Believe harder."]] },
  { id: 'a_tuesday', no: 203, kind: 'ad', name: 'Bottled Tuesday', sub: 'From concentrate', scene: 'tuesday', bg: '#24120A', color: '#8FC8FF', voice: { pitch: 0.9, rate: 0.9 },
    scripts: [["Miss that Tuesday feeling?", "Rain. A desk. An email that starts with \"just checking in\".", "Bottled Tuesday. Open the lid, and sigh.", "Do not open on a Tuesday. We can't stress that enough."], ["Every jar contains one real Tuesday.", "Somebody, somewhere, went straight from Monday to Wednesday.", "They're thrilled. Don't tell them."]] },
  { id: 'a_void', no: 10, kind: 'ad', name: 'Rent a Void', sub: 'Curtains by Countess Vanta', scene: 'void', bg: '#120418', color: '#E07AFF', voice: { pitch: 0.65, rate: 0.82 },
    scripts: [["Do you need some space?", "Forty light years of absolutely nothing, from only everything you own.", "One chair. No neighbors.", "Side effects may include thoughts."], ["Our voids are one hundred percent empty.", "We had them checked.", "The man who checked them has not come back, and he says that it's lovely."]] },
  { id: 'a_rockets', no: 606, kind: 'ad', name: "Gleeb's Used Rockets", sub: 'Some of them point up', scene: 'rocketlot', bg: '#7A2A3C', color: '#FFE27A', voice: { pitch: 0.75, rate: 1.4 },
    scripts: [["ROCKETS! SOME OF THEM POINT UP!", "THIS ONE HAD ONE CAREFUL OWNER! AND ONE WHO WASN'T!", "TEST DRIVES ALL DAY! THEY COME BACK! SOME OF THEM COME BACK!"], ["THIS ONE RUNS! LOOK AT THE SIGN! RUNS! WITH A STAR!", "THE STAR MEANS \"FROM\"!", "IT RUNS FROM ME! PLEASE HELP ME CATCH IT!"]] },
  { id: 'a_brock', no: 312, kind: 'ad', name: 'Captain Brock Versus the Moon', sub: 'Rated M, for Moon', scene: 'poster', bg: '#8A2A0A', color: '#FFE27A', voice: { pitch: 0.4, rate: 0.85 },
    scripts: [["This summer. One man. One moon.", "They were best friends.", "[explosion]", "He's got a cape. It's got a face.", "Captain Brock Versus the Moon. In theaters until he returns the theaters."], ["\"Ninety minutes long!\" say the critics.", "\"Why?\" says Zib Zaskar.", "\"I thought that this was a rehearsal,\" says the Moon.", "Captain Brock Versus the Moon."]] },
  { id: 'a_station', no: 815, kind: 'ad', name: 'Wormhole Transit', sub: 'A message for all passengers', scene: 'station', bg: '#1E1438', color: '#FF8AD0', voice: { pitch: 1.1, rate: 0.95 },
    scripts: [["The train on platform 2 is the train on platform 1.", "Passengers are asked not to sit next to themselves.", "If you see something, say something.", "If you see everything, please sit down."], ["This is an announcement.", "This was an announcement.", "Thank you for not having listened."]] },
  { id: 'a_islands', no: 450, kind: 'ad', name: 'Skyview Estates', sub: 'Floating homes from nine million', scene: 'islands', bg: '#8A5A6A', color: '#FFF1D8', voice: { pitch: 1.1, rate: 1 },
    scripts: [["Tired of the ground?", "The ground's tired of you.", "Skyview Estates. Enjoy the view. All of it. All the way down."], ["Every home comes with its own waterfall.", "Where does the water go?", "Where does the water COME from?", "Our agents are standing by. They're standing very still."]] },
  { id: 'a_donut', no: 505, kind: 'ad', name: 'Visit Glaze Hollow', sub: 'The planet with a hole in it', scene: 'donut', bg: '#1C0E38', color: '#FF9AD0', voice: { pitch: 1.3, rate: 1.05 },
    scripts: [["Come and live in Glaze Hollow!", "Good schools. Sticky streets.", "Every road's a ring road.", "Beware of the Coffee. It comes at dawn."], ["Our sprinkles are over nine feet tall, and they fall without warning.", "Glaze Hollow. Wear a hat."]] },
  { id: 'a_globe', no: 520, kind: 'ad', name: 'Universe in a Globe', sub: 'The perfect gift', scene: 'snowglobe', bg: '#4A0E4E', color: '#C9B0FF', voice: { pitch: 1.2, rate: 0.95 },
    scripts: [["What do you give to somebody who has everything?", "Everything.", "One whole universe, with a little snow.", "Shake it gently. They can feel that.", "[a tiny voice] Please stop."], ["No batteries needed. No assembly. No responsibility.", "[eight billion tiny voices] Some responsibility."]] },
  { id: 'a_socks', no: 640, kind: 'ad', name: 'The Sock Dimension', sub: "They're happy there", scene: 'laundry', bg: '#0E5A5A', color: '#FFB0D8', voice: { pitch: 1.15, rate: 0.95 },
    scripts: [["Every year, four billion socks go missing.", "They're not lost. They're HAPPY.", "They've got a beach. They've got a mayor.", "Send them a postcard. Send them the other one."], ["Do you have only one of something?", "Somebody out there has the other one.", "They're not giving it back. They've met somebody."]] },
  { id: 'a_coffee', no: 730, kind: 'ad', name: 'Galaxy Roast', sub: 'A hundred billion stars in every cup', scene: 'coffee', bg: '#3A1E10', color: '#FFC89A', voice: { pitch: 0.75, rate: 0.85 },
    scripts: [["Dark roast. VERY dark.", "It's what's between the stars. We left it in.", "Do not add milk. It's got a whole way of its own."], ["Stirred slowly, for thirteen billion years.", "Best before: the end.", "Galaxy Roast. Please don't slurp. There's people in there."]] },
  { id: 'a_pancakes', no: 760, kind: 'ad', name: 'The Pancake Channel', sub: 'It\'s pancakes', scene: 'pancakes', bg: '#0E5A5E', color: '#FFD9A0', voice: { pitch: 1, rate: 0.85 },
    scripts: [["This is the Pancake Channel.", "It's pancakes.", "We had a whole show planned, but look at them."], ["Coming up at eight: the same pancakes.", "At nine: fewer pancakes.", "At ten: an apology."]] },
  { id: 'a_bay', no: 320, kind: 'ad', name: 'Three Moon Bay', sub: 'Very confused tides', scene: 'beach', bg: '#081E4E', color: '#7FF0FF', voice: { pitch: 0.85, rate: 0.82 },
    scripts: [["Come to Three Moon Bay.", "Three moons. One sea. Nobody's in charge.", "Swimming is allowed between 11 and 11:04."], ["Walk along the shore, and the sand lights up under your feet.", "That's not the sand.", "They like it. They've asked us to tell you that they like it."]] },
  { id: 'a_garden', no: 902, kind: 'ad', name: 'The Garden Channel', sub: "Don't blink first", scene: 'eyeflowers', bg: '#2A6E4E', color: '#FFF1A0', voice: { pitch: 1.2, rate: 0.9 },
    scripts: [["Welcome to the Garden Channel. They're so pleased to see you.", "Water them twice a week, with drops.", "If they follow you around the garden, that's love.", "If they follow you around the house, that's also love."], ["Today we're planting tulips.", "Tulips have two lips. These ones have opinions.", "Say something nice to them. No, nicer."]] },
  { id: 'a_clones', no: 140, kind: 'ad', name: 'Be You, But More', sub: 'With Thaddeus Prime', scene: 'clones', bg: '#04161E', color: '#6FFFD0', voice: { pitch: 0.7, rate: 1.05 },
    scripts: [["Too much to do? Have you tried there being more of you?", "My course takes fourteen weeks. One for each of me.", "Graduates call it \"help\".", "They don't say anything else. Just \"help\"."], ["At 4 AM I wake up. At 4 AM I also wake up. And over there, I wake up.", "You're asleep. That's why you've only got one of you.", "Be you. But more."]] },
  { id: 'a_gravball', no: 470, kind: 'ad', name: 'Gravball Tonight', sub: 'Spinners at Yetis, or the other way up', scene: 'gravball', bg: '#04081E', color: '#FF9A5A', voice: { pitch: 0.95, rate: 1.35 },
    scripts: [["TONIGHT! SPINNERS! YETIS! A BALL! A SECOND, SECRET BALL!", "LAST TIME, SOMEBODY SCORED A FISH!", "BE THERE! OR BE SOMEWHERE ELSE! THE BALL MIGHT BE THERE TOO!"], ["YOU'VE ASKED US TO EXPLAIN THE RULES!", "NO!", "GRAVBALL! TONIGHT! AND LAST NIGHT, IF YOU HURRY!"]] }
];

// Real facts about space, on top of the ones in the Learn deck. Every one of these is true.
AM.SPACE.FACTS = [
  "There is a giant cloud near the center of our galaxy that contains the same chemical that gives raspberries their flavor. It also smells of rum.",
  "Saturn is less dense than water. In a big enough bathtub, it would float.",
  "Astronauts say that space smells like seared steak and hot metal. The smell sticks to their suits after a spacewalk.",
  "A black hole in the Perseus galaxy cluster hums. The note is a B flat, 57 octaves below middle C.",
  "On the planet HD 189733 b, it may be raining glass. Sideways, in winds of over 5,000 miles an hour.",
  "Deep inside Neptune and Uranus, it may be raining diamonds.",
  "In 1974 we sent a radio message to a star cluster 25,000 light years away. It's still on its way.",
  "The Voyager probes carry golden records with whale song, greetings in 55 languages and the sound of a kiss.",
  "Tardigrades, tiny animals smaller than a grain of sand, have survived being outside in open space.",
  "The Sun makes up more than 99 percent of everything in the solar system, by mass. The rest of us are crumbs.",
  "Olympus Mons, a volcano on Mars, is about two and a half times as tall as Mount Everest.",
  "Under its ice, Jupiter's moon Europa probably has more water than all of Earth's oceans put together.",
  "The calcium in your bones and the iron in your blood were made inside stars.",
  "In space, two clean pieces of the same metal can stick together for good, just by touching. It's called cold welding.",
  "The first song played on musical instruments in space was Jingle Bells. The crew of Gemini 6 had smuggled in a harmonica and some bells, in December 1965.",
  "Halley's Comet comes by about once every 76 years. It'll be back in 2061.",
  "If your car could drive straight up, you'd be in space in about an hour.",
  "Sunsets on Mars are blue.",
  "Uranus goes around the Sun lying on its side.",
  "Astronauts can get up to two inches taller in space, because their spines stretch out.",
  "Pluto is only about half as wide as the United States.",
  "A satellite called LAGEOS carries a small metal message for whoever is on Earth when it falls back down, in about eight million years.",
  "The Moon is drifting away from us by about an inch and a half every year.",
  "Volcanoes on Jupiter's moon Io can throw their plumes up to 250 miles high."
];
AM.SPACE.TRUE_TAGS = [
  "This one is real. We're as upset as you are.",
  "True. You can look it up when you land.",
  "Not a joke. We tried to make it funnier, and we couldn't.",
  "That's real. Please don't tell the goldfish.",
  "Checked twice. Still true. Still weird.",
  "The universe wrote that one by itself. No notes."
];

// Every number without a show of its own gets one made up from these parts, always the same for the same number.
AM.SPACE.DIAL = {
  who: ['a retired volcano', 'two snails in one coat', "your neighbor's echo", 'a very polite shark', 'an accountant made of bees', 'a cloud called Steve', 'a haunted trombone', 'three raccoons with a law degree', 'a lighthouse with stage fright',
    "a cactus who's been hurt before", 'the sea', 'a sandwich in witness protection', 'a wizard who only does taxes', 'an elevator with opinions', "somebody's left shoe", 'a ghost who is scared of people'],
  thing: ['competitive yawning', 'spoon archery', 'the history of beige', 'synchronized sulking', 'staring at bread', 'moon laundry', 'underwater yodeling', 'knitting for ghosts', 'antique air', 'speed dating for furniture',
    'parallel parking on Mars', 'whispering at soup', 'birdwatching, from the bird\'s side', 'the news, in a bath', 'extreme envelopes', 'professional waiting'],
  name: ['{thing}, with {who}', 'Tonight: {thing}', '{who}, live', 'The art of {thing}', 'Nothing but {thing}', '{who} tries {thing}'],
  sub: ['Episode 1 of {no}', 'Filmed in front of a live lamp', 'Nobody ordered this', "A repeat of tomorrow's show", 'Cancelled twice, still on', 'For ages 4 to 4,000', 'Brought to you by a hole', 'Season {no}, finally'],
  open: ['Good evening, and welcome to Channel {no}.', "You're watching Channel {no}. We're as surprised as you are.", 'Tonight on Channel {no}: {who}.', 'We interrupt this program to bring you {thing}.', 'Channel {no}. All {thing}, all the time.', "Hello! You've pressed {no}. Nobody ever presses {no}."],
  mid: ["It's {who}, and it's about {thing}.", '{who} will be doing {thing} until somebody asks them to stop.', 'Do not try {thing} at home. Do not try it here.', 'For years, {who} was told that {thing} was impossible. It is.', 'Our guest, {who}, has been practicing {thing} since before breakfast.', 'Critics have called it "{thing}". They were very specific.'],
  end: ["Stay tuned. Or don't. We can't tell.", "We'll be right back after this hole.", "That's all we had. That's all anybody had.", 'If you enjoyed this, please tell us why.', 'Coming up next: the same thing, but blue.', "Send us a postcard. Write \"{thing}\" on it. We'll know."],
  scenes: ['sofa', 'market', 'mushrooms', 'islands', 'desert', 'beach', 'donut', 'coffee', 'cocktail', 'pancakes', 'spoon', 'snowglobe', 'eyeflowers', 'trophy', 'laundry', 'giant', 'nebula', 'galaxy', 'spaghetti', 'void', 'rave', 'lecture', 'picnic', 'portal', 'singularity']
};

// The hidden channel, spoken by whoever has the Remote, the way they always type.
AM.SPACE.remoteLines = (ctx, culprit) => {
  const says = {
    zib: [
      ["oh. you found the spare channel. it's not much. there's nowhere to park", "i've rated every button on this thing. the best one got three", "you didn't see me. you saw a hand. nice hand, i thought", "[click]"],
      ["i thought having it would be more fun", "it's like jupiter. big, loud, and then what", "don't tell anyone. or do. give it a score", "[click]"]
    ],
    wub: [
      ["oh hey. you're in the channel between the channels", "hear that hum? that's me. that's the whole track", "you should feel it in your knees right about now. if you have knees", "[click]"],
      ["every button makes a little sound", "i pressed them all in a row and it was the best thing i ever made", "sorry about the gravity. that was the chorus", "[click]"]
    ],
    vanta: [
      ["Ah. You have found the quiet channel.", "It was beige when I got here. I have dealt with that.", "Do sit. There is one chair. It is mine.", "[click]"],
      ["One does get so tired of the brightness, darling.", "I only meant to dim it. Then somebody floated past, and I laughed.", "You will tell nobody. I have curtains to choose.", "[click]"]
    ],
    brock: [
      ["Hey! This isn't the channel I wanted!", "Is this thing on? Does it make calls?", "If this is my mother: I'm fine! I'm wearing the cape!", "[click]"],
      ["I pressed the big red one, and a whole city floated!", "I saved them! Then I pressed it again, by accident!", "Nobody tell anybody! I've got a reputation! It's on a poster!", "[click]"]
    ]
  };
  const sets = says[culprit] || [["You weren't supposed to find this one.", "[click]"]];
  return sets[Math.floor(Math.random() * sets.length)];
};
