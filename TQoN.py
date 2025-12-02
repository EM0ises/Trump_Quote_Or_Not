import random

# Real quotes formatted as a Python list of strings (as provided by you, links removed)
real_trump_quotes = [
    "In Springfield [Ohio], they’re eating the dogs, the people that came in. They’re eating the cats. They’re eating—they’re eating the pets of the people that live there.",
    "No! Get those lights off! Off! Turn ‘em off! They’re too–they’re too bright. Turn ‘em off! Turn ‘em off! Let’s go, ready? *chants* TURN OFF THE LIGHTS! TURN OFF THE LIGHTS!",
    "Abu Bakar al-Baghdadi… is dead.",
    "Latin music superstar Nicky Jam. Do you know Nicky? She’s hot. Where is Nicky? Where is Nicky? Thank you, Nicky. Great to be having you here. Oh look. I’m glad he came up!",
    "Total control. Bing! Bing! Bong! Bong! Bing-bing! You know that",
    "Jeb Bush: This is a tough business, to run for president\nDJT: Oh, you’re a tough guy, Jeb.\n*clamouring ensues*",
    "I have a great relationship with the blacks. I’ve always have a great relationship with the blacks.",
    "We won with young. We won with old. We won with highly educated. We won with poorly educated, I love the poorly educated.",
    "–in the United States. *takes a pause to drink a water bottle* From China",
    "Darling, is the wind blowing today? I’d like to watch television, darling.",
    "Nobody has done more for the black community than Donald Trump. And if you look, with the exception, of Abraham Lincoln–possible exception–but the exception of Abraham Lincoln…",
    "I will give him 10 strokes",
    "She [Kamala Harris] was always of Indian heritage, and she was only promoting Indian heritage. I didn’t know she was black, until a number of years ago when she happened to turn…black, and she wants to be known as black. So, I don’t know, is she Indian or is she black\nOther voice: She has always identified as a black–",
    "We have to–we have to win in November, or we’re not gonna have Pennsylvania! They’ll change the name, they’re going to change the name for Pennsylvania.",
    "Like, you’ll go ‘Person, Woman, Man, Camera, TV’. So, they say could you repeat that? So, I said, ‘Yeah, so it’s Person, Woman, Man Camera, TV’ ‘Okay, that’s very good. If you get it in order, you get extra points’.",
    "‘Silence of the Lamb’ Has anyone ever seen the ‘Silence of the Lamb’? The late, great Hannibal Lector. He’s a wonderful man. He often times would have a friend for dinner.",
    "We are also praying for the people of Puwerto Reeko. We love Puwerto Reeko. Puwerto Reeko.",
    "He took showers with the other pros. They came out of there, they said, ‘Oh my god… that’s unbelievable.’",
    "Look at my African-American over here! Look at him! Are you the greatest? You know what I’m talking about? Okay.",
    "This is a tough hurricane. One of the wettest we’ve ever seen from the standpoint of water.",
    "I’ll kiss every guy–man and woman, man and woman. Look at that guy, how handsome he is. I’ll kiss him, not, not with a lot of enjoyment, but that’s okay.",
    "I think we’re gonna have a good night, tonight, are we going home to watch television? I think we’re gonna have a good night, tonight.",
    "I’m the one that brought back football. By the way, I brought back Big 10 football. It was me, and, I’m very happy to do it, and the people of Ohio are very proud of me.",
    "Well, I could stand in the middle of 5th Avenue and shoot somebody, and I wouldn’t lose any voters, okay? It’s like, incredible.",
    "DJT: I would say, ‘Happy Birthday, Kamala’ She’s turning 60. Uh–\nReporter: Did you get her some fries?\nDJT: I think I’ll get her some flowers. Maybe I’ll get her some fries, you’re right, that might be–I’ll give her some McDonald’s–I’ll get her a McDonald’s hamburger.\nReporter: Thank you",
    "They’re remaking Indiana Jones without Harrison Ford. You can’t do that! And now, they’re making Ghostbusters with only women. What’s going on???",
    "White males are way up–white males have gone through the roof. White males way up.",
    "Abdul, is the head of the Taliban. He is still the head of the Taliban. And I told Abdul, ‘Don’t do it anymore, you’re gonna have problems.’ And he said, ‘Why do you send me a picture of my house?’ I said, ‘You’re gonna have to figure that out, Abdul’",
    "Two days ago, he said he would take his pants off and moon everybody. And that’s fine, nobody reports that.",
    "I’m like the father, I consider myself to be the father of fertilization. Remember?",
    "You know, I have a friend. Big guy, one of the biggest in the world.",
    "In terms of computer, I would say he’s probably about as good as you could get.",
    "Palm trees are hit by hurricanes. With them, it’s like ho-hum. You ever see–everything’s gone except the palm trees. Because they’ve been hit by hurricanes for two million years, and they see a hurricane coming, and they just ‘Poom! Boom!’ You ever see it, ‘Poom! Boom!’",
    "You know that paper is more sophisticated now, than computers",
    "Man: Gays for Trump!\nDJT: Where’s Gays for Trump?\nMan: We’re over here. Gays for Trump!\nDJT: You don’t look gay.",
    "So I said, ‘There’s a shark ten yards away from the boat, ten yards.’ Or here, ‘Do I get electrocuted if the boat is sinking–water goes over the battery, the boat is sinking–do I stay on top of the boat, and get electrocuted, or do I jump over by the shark and not get electrocuted?’ Because I will tell you, he didn’t know the answer. He said, ‘You know, nobody’s ever asked me that question.’ I said, ‘I think it’s a good question. I think there’s a lot of electric current coming through that water.’",
    "Now, all I know about magnets is this: give me a glass of water, let me drop it on the magnet–that’s the end of the magnets.",
    "…that China has total respect for Donald Trump, and for Donald Trump’s, very, very large… a brain.",
    "I don’t care how sick you are. I don’t care if you just came back from the doctor, and he gave you the worst possible prognosis, meaning it’s over. You won’t be around in two weeks, it doesn’t matter. Hang out until November 8th. Get out and vote. We love you, and we’ll remember you always.",
    "This is an island, surrounded by wodder, big wodder, ocean wodder.",
    "The people of India are going crazy that President Obama was constantly chewing gum, and then, on top of that, he took it out of his mouth, and put it back. You can’t do it! It’s disgusting.",
    "If they win this election, every one of you will be gone.",
    "…but on the other hand, their windmills are causing whales to die in numbers never seen before…",
    "‘Could I ask you a question? How do you do it?’ \nI say, ‘Do what?’ \n‘How do you get up in the morning and put your pants on? How do you put the pants on?’ \n‘I’ll explain it to you, someday.’",
    "And he referred to my hands: if they’re small, something else must be small. I guarantee there’s no problem. I guarantee you.",
    "I’m very highly educated. I know words, I have the best words.",
    "Barack voted against the border wall, oh, that’s a good thing to vote for. He voted against Kate’s Law. And he voted for “Obamna”.",
    "…but they want Starling, so I said, uh, “Whatever it is, let’s so–I call Elon, I say–and you can’t–he’s really popular–it’s very hard to get–but they need it and they need big doses of it, like fast.",
    "People are flushing toilets 10 times, 15 times, as opposed to once. They end up using more water, so, EPA is looking at that very strongly.",
    "[Trump is surrounded by bodyguards and a crowd of people, inside a Baskin Robbins?] So everybody wants a Blizzard. What the hell is a Blizzard?",
    "[Trump’s debate with Hilary] \nHilary: He didn’t get an Emmy for his TV program three years in and row, and he started tweeting that the Emmys were rigged against– \nTrump: Should’ve gotten it",
    "I did everything right, and they indicted me.",
    "If you repeat them out of order, it’s okay, but, but, you know, it’s not as good, but then when you go back about 20, 25 minutes later and they say go back to that qu–they don’t tell you this–go back to that question, and repeat them, “can you do it?” and you go, “Person, Woman, Man, Camera, TV”. They say, “That’s amazing. How did you do that?” “I do it because I have like, a. good memory, because I’m cognitively there.”",
    "As bad as that hurricane was–and that was a bad one, that was a big water job, right? They kept coming in and going back, they couldn’t get rid of it–",
    "Jeb Bush: Mom–my mom is the strongest person I know–It’s not about– \nTrump: She should be running.",
    "Which means, what? “No more Oreos!” “No more Oreos!” [crowd cheering] “No more Oreos!” Oh, it’s gonna be tough getting off Oreos.",
    "Biden: I wanna make sure– \nHost: Mr President [Trump], can you let him finish, sir? \nBiden: He doesn’t know how to do that. He has, you know– \nTrump: smirks You’d be surprised.",
    "Interviewer: You’ve called women you don’t like: “fat pigs”, “dogs”, “slobs”, and “disgusting animals”. Your Twitter account– \nTrump: Only Rosie O’Donnell.",
    "You know, something very nice just happened to me, a man came up to me, and he handed me his Purple Heart… I always wanted to get the Purple Heart–this was… much easier.",
    "A travesty, it was a vicious–it was water, the water was–the worst we’d ever seen, it was a water hurricane, that’s what it was.",
    "‘Cause it’s sort of gross to talk about, right? So I wont’t–I won’t talk about the fact that people have to flush their toilet 15 times. [crowd cheers] Okay? I will not talk about it. I’ll only talk about showers, and, okay? But, there is three things–I won’t talk about it.",
    "They say the new thing is hydrogen cars, but they’re having a problem. If it explodes, you end up about seven blocks away and you’re dead.",
    "We have a tremendous problem in New York, because President Obama would not stop the flights, so now we’ve got Ebola.",
    "[2024 debate with Kamala Harris]\nShe did things that nobody would ever think of. Now, she wants to do transgender operations on illegal aliens that are in prison.",
    "Do you mind if I sit back a little? Because your breath is very bad.",
    "No dream is too big. No challenge is too great. Nothing we want for our future is beyond our reach.",
    "People love me. And you know what, I have been very successful. Everybody loves me.",
    "I own buildings. I'm a builder; I know how to build. Nobody can build like I can build. Nobody. And the builders in New York will tell you that. I build the best product.",
    "Sometimes by losing a battle you find a new way to win the war.",
    "You have to think anyway, so why not think big?",
    "I actually don't have a bad hairline.",
    "When somebody challenges you, fight back. Be brutal, be tough.",
    "I wouldn't mind a little bow. In Japan, they bow. I love it. Only thing I love about Japan.",
    "I don't like losers.",
    "I've always won, and I'm going to continue to win. And that's the way it is.",
    "Without passion you don't have energy, without energy you have nothing.",
    "Part of being a winner is knowing when enough is enough. Sometimes you have to give up the fight and walk away, and move on to something that's more productive.",
    "My whole life is about winning. I don't lose often. I almost never lose.",
    "Owning a great golf course gives you great power.",
    "I like thinking big. If you're going to be thinking anything, you might as well think big.",
    "One of the key problems today is that politics is such a disgrace, good people don't go into government.",
    "What separates the winners from the losers is how a person reacts to each new twist of fate.",
    "I'm the Ernest Hemingway of 140 characters.",
    "The point is that you can't be too greedy.",
    "I have an attention span that's as long as it has to be.",
    "Everything in life is luck.",
    "It's always good to be underestimated.",
    "As long as you're going to be thinking anyway, think big.",
    "Anyone who thinks my story is anywhere near over is sadly mistaken.",
    "I try to learn from the past, but I plan for the future by focusing exclusively on the present. That's where the fun is.",
    "In the end, you're measured not by how much you undertake but by what you finally accomplish.",
    "That's one of the nice things. I mean, part of the beauty of me is that I'm very rich.",
    "Sometimes your best investments are the ones you don't make.",
    "I apologize when I'm wrong.",
    "Politicians can't manage. All they can do is talk.",
    "I'm a believer in the polls, by the way. Rarely do you see a poll that's very far off.",
    "Money was never a big motivation for me, except as a way to keep score. The real excitement is playing the game.",
    "I always look at it that I work with my employees as opposed to them working for me.",
    "Show me someone without an ego, and I'll show you a loser.",
    "Get going. Move forward. Aim High. Plan a takeoff. Don't just sit on the runway and hope someone will come along and push the airplane.",
    "I've read hundreds of books about China over the decades. I know the Chinese. I've made a lot of money with the Chinese. I understand the Chinese mind.",
    "I don't hire a lot of number-crunchers, and I don't trust fancy marketing surveys. I do my own surveys and draw my own conclusions.",
    "Watch, listen, and learn. You can't know it all yourself. Anyone who thinks they do is destined for mediocrity.",
    "My motto is: Always get even. When somebody screws you, screw them back in spades.",
    "I like to think of the word FOCUS as Follow One Course Until Successful.",
    "Success comes from failure, not from memorizing the right answers.",
    "Good publicity is preferable to bad, but from a bottom-line standpoint, bad publicity is sometimes better than no publicity at all. Controversy, in short, sells.",
    "My style of deal-making is quite simple and straightforward. I aim very high, and then I just keep pushing and pushing and pushing to get what I'm after.",
    "There's an old German proverb to the effect that fear makes the wolf bigger than he is, and that is true.",
    "And if it can't be fun, what's the point?",
    "When you are wronged repeatedly, the worst thing you can do is sit back and take it. Fight back!",
    "I've always felt that a lot of modern art is a con, and that the most successful painters are often better salesmen and promoters than they are artists.",
    "Remember There's No Such Thing As An Unrealistic Goal – Just Unrealistic Time Frames.",
    "I discovered, for the first time but not the last, that politicians don't care too much what things cost. It's not their money.",
    "If you're interested in balancing work and pleasure, stop trying to balance them. Instead make your work more pleasurable.",
    "We need a president with tremendous intelligence, smarts, cunning, strength and stamina.",
    "Sometimes you need conflict in order to come up with a solution. Through weakness, oftentimes, you can't make the right sort of settlement, so I'm aggressive, but I also get things done, and in the end, everybody likes me.",
    "The most basic duty of government is to defend the lives of its own citizens. Any government that fails to do so is a government unworthy to lead.",
    "Experience taught me a few things. One is to listen to your gut, no matter how good something sounds on paper. The second is that you're generally better off sticking with what you know. And the third is that sometimes your best investments are the ones you don't make.",
    "I win at golf. I'm a club champion many times at different clubs. I can sink the three-footer on the 18th hole when others can't.",
    "I'll drink water. Sometimes tomato juice, which I like. Sometimes orange juice, which I like. I'll drink different things. But the Coke or Pepsi boosts you up a little.",
    "I have a great relationship with the Mexican people.",
    "We have to go see Bill Gates and a lot of different people that really understand what's happening. We have to talk to them, maybe in certain areas, closing that Internet up in some way. Somebody will say, 'Oh, freedom of speech, freedom of speech.' These are foolish people."

]

fake_trump_quotes = [
    "People keep saying I exaggerate, but nobody exaggerates better than me. I'm the world champion of not exaggerating.",
    "I saw a laptop once that was so slow it must've been built by my political opponents. Total disaster of a computer. Very sad.",
    "I walked into a buffet, and they said I couldn't take more plates. I told them I always take more plates. It's called being a leader.",
    "Some people read books. I read crowds. Much faster, much louder, and the crowds usually agree with me more.",
    "I once tried yoga. Tremendous stretching. They told me to relax, and I said I already relax better than anyone.",
    "My doctor told me I have the blood pressure of a teenager. A very successful teenager. Probably the most successful teenager ever.",
    "I invented the thumbs up. Before me, people just stared at each other. Now everyone does it. You're welcome.",
    "They said I couldn't golf and run a country at the same time. I said watch me. And I did both, tremendously.",
    "I once ate a taco bowl so good, I called the chef personally. He cried. Beautiful tears. The best tears.",
    "NASA called me about the moon. They wanted advice. I said make it shinier. They're working on it.",
    "My hair has been studied by scientists. They can't figure it out. It's like a beautiful mystery on my head.",
    "I don't need sleep. Sleep needs me. I close my eyes for two hours and wake up more powerful than ever.",
    "The ocean is big, but my ideas are bigger. Much bigger. The ocean is jealous, frankly.",
    "I was once offered a role in a movie. I turned it down. Too easy. I prefer the real drama of politics.",
    "Coffee doesn't wake me up. I wake coffee up. Every morning it sees me and gets nervous.",
    "My handshake has ended wars. Not officially, but people have told me. Strong people. Military people.",
    "I told my chef to make the best steak in the world. He did. Then I told him to make it better. He cried again.",
    "Trees respect me. I walk through a forest and they stand up straighter. It's a natural thing.",
    "I once looked at a map so hard, I discovered a new country. They're still verifying it, but it's there.",
    "The sun rises because I allow it. I have a great relationship with the sun. Tremendous warmth between us.",
    "My suits are so well-tailored that other suits feel embarrassed. Sad, really. Suit depression is real.",
    "I don't use GPS. Roads just know where I want to go. They've been briefed.",
    "When I snap my fingers, deals close. It's like magic, but real. Business magic.",
    "Elevators go faster when I'm in them. They know I'm busy. Very respectful machines.",
    "I've been told my voice could calm hurricanes. We haven't tested it yet, but soon. Very soon.",
    "Dogs love me more than they love their owners. It's awkward sometimes, but I understand. I'm very lovable.",
    "I once fixed a printer just by looking at it. IT people were amazed. They gave me a certificate.",
    "My birthday should be a national holiday. Many people are saying it. Millions, actually.",
    "I taught a parrot to say 'tremendous.' Now it won't stop. Very smart bird. Reminds me of me.",
    "Rainbows appear when I'm having a good day. It's not science, it's just how the universe works.",
    "I don't read menus. Menus read me. The chef knows exactly what I want before I sit down.",
    "Time zones were invented because the world couldn't handle being on my schedule all at once.",
    "I once arm-wrestled a bear. The bear asked for a rematch. I declined. Too easy the first time.",
    "Clouds part when my plane takes off. It's not weather, it's respect.",
    "I have a golden toilet, but I barely use it. It's more of a trophy. A sitting trophy.",
    "Fish swim faster when I'm near the water. They're showing off. I appreciate the effort.",
    "My signature is worth more than most people's houses. I've had it appraised. Multiple times.",
    "Mountains look taller when I'm standing next to them. It's an optical illusion caused by my presence.",
    "I sneezed once and the stock market went up. Coincidence? I don't think so.",
    "Birds migrate based on my travel schedule. They follow me south. Very loyal birds.",
    "I can taste colors. Not everyone can do that. It's a gift. A delicious, colorful gift.",
    "My shadow has its own security detail. Can't be too careful these days.",
    "I once told a joke so funny, three countries changed their national anthems to include it.",
    "Mirrors practice before I look into them. They want to look their best for me.",
    "My wifi password is so secure, even I don't know it. But the internet still lets me in. Respect.",
    "Grass grows greener on my side of the fence. The neighbors have noticed. They're very jealous.",
    "I invented the power nap. Before me, naps were weak. Sad little naps. I made them powerful.",
    "Clocks run on time because they know I'm watching. When I look away, they get lazy.",
    "I once high-fived someone so hard, they became successful. He's a CEO now. You're welcome, Jeff.",
    "My refrigerator is always full. Food appears because it wants to be near me. Magnetic personality.",
    "Stars align when I make decisions. Astrologers have confirmed this. Very talented astrologers.",
    "I don't get jet lag. Jet lag gets me lag. Then it apologizes and goes away.",
    "Fireworks are louder when I'm at the show. They're performing for me specifically.",
    "I once whispered to a horse and it started a successful podcast. True story. Very successful horse.",
    "My sneakers never get dirty. Dirt is afraid of me. It stays on the ground where it belongs.",
    "I've been to the future. It's nice. I'm still president there. People are very happy.",
    "Escalators speed up when I step on them. They know I have places to be. Important places.",
    "I once blinked and solved a math problem. No one saw it happen, but I did. Tremendous blinking.",
    "My reflection waves at me first. It's polite. We have a great relationship, me and my reflection.",
    "Gravity works harder when I'm around. It wants to impress me. Very hardworking gravity.",
    "I don't use bookmarks. Books remember where I stopped reading. They're trained.",
    "My phone never dies. It's afraid of disappointing me. Very loyal device. The best device.",
    "I once told a cloud to rain, and it did. Then I told it to stop, and it stopped. Total control.",
    "The Eiffel Tower leans towards me when I visit Paris. It's trying to get closer. Very flattering.",
    "I negotiated with my alarm clock. Now it asks permission before ringing. We have an understanding.",
    "My cologne is so good, flowers turn to smell me when I walk by. Even the plastic ones.",
    "I once won a staring contest with the sun. It blinked first. Had to put on sunglasses.",
    "Airports run more efficiently when I'm there. The planes know I'm watching. They hustle.",
    "I don't get headaches. Headaches get me-aches. Then they give up and go bother someone else.",
    "The wind changes direction to keep my hair perfect. We have an arrangement. Very cooperative wind.",
    "I once gave a speech so good, the microphone applauded. True story. Electronic applause.",
    "My golf balls fly straighter because they're afraid of disappointing me. Performance anxiety helps them.",
    "Libraries get quieter when I enter. Even the books stop whispering. It's respect.",
    "I taught my car to parallel park itself. Not with technology. With motivation. I motivated it.",
    "The moon got brighter after I mentioned it looked dim. It took my feedback very seriously.",
    "I don't get lost. Places rearrange themselves to match where I think I am.",
    "My toaster makes perfect toast every time. It knows the consequences of failure.",
    "Thunderstorms postpone themselves when I have outdoor events. Professional courtesy.",
    "I once shook hands with someone so firmly, they got promoted the next day. Cause and effect.",
    "Flowers bloom when I compliment them. They like the positive reinforcement. Very emotional flowers.",
    "My calculator does math faster because it doesn't want to keep me waiting. Smart machine.",
    "Traffic lights turn green when they see my car coming. They've been trained. Very efficient.",
    "I invented the concept of winning. Before me, there was just finishing. I made it better.",
    "Snow falls softer on my properties. The flakes are more respectful. Premium snowfall.",
    "I once looked at a building, and it added three floors. Inspired architecture. Very motivated building.",
    "My socks never get lost in the dryer. They're too scared to separate. Loyal socks.",
    "Batteries last longer in my devices because they're honored to power my things.",
    "I don't use spellcheck. Dictionaries check their spelling against my tweets. I'm the standard.",
    "Elevators play better music when I'm inside. They want to impress me. Works every time.",
    "My umbrella never flips inside out. The wind knows better. Respectful gusts.",
    "I once told a river to flow faster, and it did. Very obedient river. Tremendous current.",
    "Cameras add ten pounds to everyone except me. They subtract ten. It's a compliment from technology.",
    "My dentist says I have the best teeth he's ever seen. He cried a little. Happy tears.",
    "Crossword puzzles solve themselves when I pick them up. They don't want to waste my time.",
    "I don't wait in lines. Lines wait for me to acknowledge them. Then I walk past.",
    "My watch runs perfectly. Other watches set themselves by looking at mine. I'm the reference.",
    "Volcanoes don't erupt near my properties. Professional courtesy. Geological respect.",
    "I once gave a fish a pep talk, and it became a shark. Motivational transformation.",
    "My ice cream doesn't melt. It's too intimidated to change states. Frozen with respect.",
    "Wi-Fi signals get stronger around me. They compete for my attention. Very ambitious signals.",
    "I don't get mosquito bites. Mosquitoes know I'd negotiate a very bad deal for them.",
    "My shadow is always perfectly proportioned. Other shadows are jealous. Shadow envy is real.",
    "Escalators speed up for me, but gently. They know I don't like surprises. Thoughtful machines.",
    "I once smiled at a wilting plant, and it bloomed immediately. Horticultural charisma.",
    "My pilot always lands perfectly because he knows I'm grading him. Constant evaluation helps.",
    "Doors open for me before I reach them. They sense my approach. Very intuitive doors.",
    "I don't need a weatherman. The weather tells me directly what it's planning. We communicate.",
    "My coffee stays hot exactly as long as I need it to. It respects my schedule.",
    "I taught a goldfish to do tricks. Now it has its own Instagram. Very entrepreneurial fish.",
    "Mountains look smaller from my perspective because they know their place. Humble geography.",
    "I once negotiated with my allergies. Now they only bother me when it's convenient.",
    "My shoes stay tied all day. They understand the importance of reliability. Committed laces.",
    "I don't age. Time respects me too much to leave marks. Very considerate time.",
    "Parking spots appear when I need them. It's not luck, it's reputation. The lot knows I'm coming.",
    "I once told a vending machine to give me two items. It did. Machine negotiation.",
    "My barbershop doesn't have mirrors. The barbers just know what perfection looks like.",
    "Airplanes are quieter when I'm on board. The engines lower their voices. Cabin respect.",
    "I don't get paper cuts. Paper is afraid of my blood. Very intimidated stationery.",
    "My pen never runs out of ink. It refills itself through determination. Self-motivated pen.",
    "I once looked at a computer, and it upgraded itself. Hardware motivation. Inspired components.",
    "My pillow is always the perfect temperature. It anticipates my needs. Psychic bedding.",
    "I invented the victory dance. Before me, people just stood there after winning. Sad celebrations."
]

# ===========================
# ====== GAME LOGIC =========
# ===========================

score = 0
rounds = int(input("Enter the number of rounds you want to play: "))
while rounds >= len(real_trump_quotes):
    rounds = int(input("Invalid. Please re-nter the number of rounds you want to play: "))

print("=== GUESS THE REAL TRUMP QUOTE ===")
print(" YOU WILL SEE TWO QUOTES: A AND B.")
print("ONE IS REAL, THE OTHER IS FAKE.")
print("Type 'A' or 'B' to guess")
print()

# === GAME LOOP ===

for round_number in range(1, rounds + 1):
    print(f"\n---- ROUND {round_number} ----\n")

    real_trump_quote = random.choice(real_trump_quotes)
    fake_trump_quote = random.choice(fake_trump_quotes)

    # Shuffle order
    quotes = [("REAL", real_trump_quote), ("FAKE", fake_trump_quote)]
    random.shuffle(quotes)

    # quotes[0] = (Type, Text) for A
    # quotes[1] = (Type, Text) for B

    print(f"A: {quotes[0][1]}\n")
    print(f"B: {quotes[1][1]}\n")

    # Get user guess
    user_guess = input("Which one is the REAL Trump quote? (A/B):").strip().upper()

    # Validate user input
    while user_guess not in ["A", "B"]:
        user_guess = input(("Sorry, bud! Pick either A or B! Please re-enter your choice: ")).strip().upper()

    chosen = quotes[0] if user_guess == "A" else quotes[1]

    if chosen[0] == "REAL":
        print("\nCorrect! You got the real Trump quote!")
        score += 1
    else:
        print("\n*Buzzer* WRONG! That was a fake Trump quote.\n")
        # Display the real Trump quote
        for label, quote in [("A", quotes[0]), ("B", quotes[1])]:
            if quote[0] == "REAL":
                print(f"The real quote was option {label}:\n{quote[1]}\n")

# ==============================
# ===== GAME OVER PRINTOUT =====
# ==============================

print("======== GAME OVER ========")
print((f"You scored {score} out of {rounds} possible points."))
