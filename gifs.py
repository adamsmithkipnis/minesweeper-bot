"""Tenor GIFs for soundalike squares and the first check mark.

Each square's GIF rides along with the reply to the player whose move opened
it (see quips.py for the text line). The bot attaches it the way Bluesky's
own GIF picker does: an external embed pointing at media.tenor.com with the
size in `hh`/`ww`, which the app recognises and plays inline. The square's
text line and the score never depend on it: if the GIF cannot be attached,
the reply goes out without it.

The list was picked by hand (December 2026). Each entry carries its Tenor
page as a comment so it can be found again. To add one, take the page's full
GIF (the media.tenor.com URL whose id ends AAAAC), its pixel size, a one-line
description for alt text, and the still preview (the same id ending AAAAN,
as .png) — tools/resolve_gif.py does all of that from the page URL.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Gif:
    url: str        # https://media.tenor.com/<id>AAAAC/<name>.gif
    width: int
    height: int
    alt: str
    thumb: str      # a still frame, uploaded as the embed's thumbnail


# The first time a player places a check mark ("check D4"), the reply that
# explains it carries this one.
CHECK = "CHECK"

GIFS = {
    'A1': [
        # https://tenor.com/view/himym-steak-sauce-gif-20847525
        Gif('https://media.tenor.com/g3Yh3an-wQYAAAAC/himym-steak-sauce.gif', 498, 315,
            'a man in a suit and tie is laying on a couch with the words steak sauce written on the bottom',
            'https://media.tenor.com/g3Yh3an-wQYAAAAN/himym-steak-sauce.png'),
    ],
    'A4': [
        # https://tenor.com/view/douglas-aircraft-company-a-4-skyhawk-a-4-a4-a4-skyhawk-gif-3276640630966243579
        Gif('https://media.tenor.com/LXj3SyFa0PsAAAAC/douglas-aircraft-company-a-4-skyhawk.gif', 320, 240,
            'a plane is flying through a cloudy sky with a great airlines logo in the upper right corner',
            'https://media.tenor.com/LXj3SyFa0PsAAAAN/douglas-aircraft-company-a-4-skyhawk.png'),
        # https://tenor.com/view/audi-drift-gif-27579490
        Gif('https://media.tenor.com/lwyW8HAUv0MAAAAC/audi-drift.gif', 498, 278,
            'a white audi driving on a dirt road',
            'https://media.tenor.com/lwyW8HAUv0MAAAAN/audi-drift.png'),
    ],
    'B4': [
        # https://tenor.com/view/look-before-you-leap-before-you-leap-metaphor-idiom-life-lesson-gif-13856344
        Gif('https://media.tenor.com/fjvpEqOt7_4AAAAC/look-before-you-leap-before-you-leap.gif', 498, 498,
            'a showtime ad for billions shows a man with a beard',
            'https://media.tenor.com/fjvpEqOt7_4AAAAN/look-before-you-leap-before-you-leap.png'),
        # https://tenor.com/view/before-neil-diamond-ooo-do-i-wanna-be-yours-song-previously-earlier-gif-21289268
        Gif('https://media.tenor.com/s-5nVBG4HmMAAAAC/before-neil-diamond.gif', 498, 498,
            'a man wearing headphones stands in front of a microphone with the word before written below him',
            'https://media.tenor.com/s-5nVBG4HmMAAAAN/before-neil-diamond.png'),
        # https://tenor.com/view/i%E2%80%99ve-seen-this-before-christian-hubicki-survivor-i've-seen-this-deja-vu-gif-5293624571036504783
        Gif('https://media.tenor.com/SXa7gCLpEs8AAAAC/i%E2%80%99ve-seen-this-before-christian-hubicki.gif', 498, 498,
            "a man with a bandana on his head says i 've seen this before with his hands on his face",
            'https://media.tenor.com/SXa7gCLpEs8AAAAN/i%E2%80%99ve-seen-this-before-christian-hubicki.png'),
        # https://tenor.com/view/mmhmm-heard-that-gif-2684626579519452014
        Gif('https://media.tenor.com/JUG1pnrUM24AAAAC/mmhmm-heard-that.gif', 300, 300,
            'a cartoon illustration of a popcorn box with arms and legs',
            'https://media.tenor.com/JUG1pnrUM24AAAAN/mmhmm-heard-that.png'),
    ],
    'B9': [
        # https://tenor.com/view/greys-anatomy-amelia-shepherd-officially-its-benign-benign-benign-tumor-gif-24346797
        Gif('https://media.tenor.com/WJNqoGO8rLIAAAAC/greys-anatomy-amelia-shepherd.gif', 498, 278,
            'a woman in a lab coat is pointing at a brain scan with the words " officially it \'s benign " behind her',
            'https://media.tenor.com/WJNqoGO8rLIAAAAN/greys-anatomy-amelia-shepherd.png'),
    ],
    'C3': [
        # https://tenor.com/view/star-wars-c3po-were-doomed-doomed-we-are-doomed-gif-18829104
        Gif('https://media.tenor.com/T6U1_ahsOEcAAAAC/star-wars-c3po.gif', 498, 311,
            "a golden robot says we 're doomed in a white room",
            'https://media.tenor.com/T6U1_ahsOEcAAAAN/star-wars-c3po.png'),
        # https://tenor.com/view/star-wars-c3po-oh-no-worried-revenge-of-the-sith-gif-16153499
        Gif('https://media.tenor.com/11isSUwosvsAAAAC/star-wars-c3po.gif', 498, 211,
            'a gold robot is standing in a hallway with a few lockers',
            'https://media.tenor.com/11isSUwosvsAAAAN/star-wars-c3po.png'),
    ],
    'C4': [
        # https://tenor.com/view/rico-kaboom-explosion-penguins-of-madagascar-gif-12302641906520960881
        Gif('https://media.tenor.com/qrvDob0EL3EAAAAC/rico-kaboom.gif', 480, 270,
            'a penguin is standing in front of a christmas tree in a living room',
            'https://media.tenor.com/qrvDob0EL3EAAAAN/rico-kaboom.png'),
    ],
    'D8': [
        # https://tenor.com/view/date-night-dog-spaghetti-lady-and-the-tramp-kiss-gif-15556098
        Gif('https://media.tenor.com/O0HgVTyRzcMAAAAC/date-night-dog.gif', 498, 498,
            'a cartoon of lady and the tramp with the words date night in pink',
            'https://media.tenor.com/O0HgVTyRzcMAAAAN/date-night-dog.png'),
        # https://tenor.com/view/shark-bait-gif-14344994179774906901
        Gif('https://media.tenor.com/xxOoNBaHghUAAAAC/shark-bait.gif', 498, 279,
            'a group of cartoon characters with the words date night ooh ha ha written below them',
            'https://media.tenor.com/xxOoNBaHghUAAAAN/shark-bait.png'),
    ],
    'F1': [
        # https://tenor.com/view/abster-abstract-car-f1-racing-gif-13223919384539338490
        Gif('https://media.tenor.com/t4TMne3elvoAAAAC/abster-abstract.gif', 498, 498,
            'a cartoon of a penguin driving a red bull racing car',
            'https://media.tenor.com/t4TMne3elvoAAAAN/abster-abstract.png'),
        # https://tenor.com/view/charles-leclerc-leclerc-spin-leclerc-spin-f1-gif-14607760747689287807
        Gif('https://media.tenor.com/yrkxATnqIH8AAAAC/charles-leclerc-leclerc.gif', 498, 281,
            'a red and white race car with the word peroni on the side',
            'https://media.tenor.com/yrkxATnqIH8AAAAN/charles-leclerc-leclerc.png'),
        # https://tenor.com/view/charles-leclerc-leclerc-scuderia-ferrari-scuderia-ferrari-hp-ferrari-gif-15717017815769762583
        Gif('https://media.tenor.com/2h4Qbl1xSxcAAAAC/charles-leclerc-leclerc.gif', 480, 480,
            'a race car with peroni written on the side',
            'https://media.tenor.com/2h4Qbl1xSxcAAAAN/charles-leclerc-leclerc.png'),
        # https://tenor.com/view/oscarpiastri-f1-formula1-piastri-spin-piastri-gif-10779909688786767220
        Gif('https://media.tenor.com/lZnuv17tTXQAAAAC/oscarpiastri-f1.gif', 498, 281,
            'oscar piastri is driving a race car on a track with the words weeeee on the bottom',
            'https://media.tenor.com/lZnuv17tTXQAAAAN/oscarpiastri-f1.png'),
    ],
    'F5': [
        # https://tenor.com/view/avett-tickets-gif-27558927
        Gif('https://media.tenor.com/lP-aQTjsGwAAAAAC/avett-tickets.gif', 498, 498,
            'a black cat is playing with a laptop that says refresh on it',
            'https://media.tenor.com/lP-aQTjsGwAAAAAN/avett-tickets.png'),
        # https://tenor.com/view/gumball-cartoon-network-hit-it-again-wb-darwin-gif-716544406854495399
        Gif('https://media.tenor.com/CfGtV3Ra7KcAAAAC/gumball-cartoon-network.gif', 498, 281,
            'a cartoon of a desk with a computer and a poster on the wall that says cn',
            'https://media.tenor.com/CfGtV3Ra7KcAAAAN/gumball-cartoon-network.png'),
        # https://tenor.com/view/big-bang-theory-refresh-tbbt-gif-5971616
        Gif('https://media.tenor.com/92p6kRHYgZIAAAAC/big-bang-theory-refresh.gif', 498, 278,
            'a group of people are sitting on a couch with laptops and the word refresh is on the screen',
            'https://media.tenor.com/92p6kRHYgZIAAAAN/big-bang-theory-refresh.png'),
        # https://tenor.com/view/keyboard-hyperx-rgb-hyperx-family-hyperx-gaming-gif-17743647
        Gif('https://media.tenor.com/1pj30gX9wAcAAAAC/keyboard-hyperx.gif', 498, 278,
            'a close up of a person pressing a hyperx key',
            'https://media.tenor.com/1pj30gX9wAcAAAAN/keyboard-hyperx.png'),
        # https://tenor.com/view/f5-refresh-reload-gif-15071315
        Gif('https://media.tenor.com/U02D0xGuKgMAAAAC/f5-refresh.gif', 498, 410,
            'a person pressing the f5 key on a computer keyboard',
            'https://media.tenor.com/U02D0xGuKgMAAAAN/f5-refresh.png'),
        # https://tenor.com/view/f5-gif-17972272838586950140
        Gif('https://media.tenor.com/-WpW7O5gYfwAAAAC/f5.gif', 498, 498,
            'a cartoon lizard sitting on top of a cell phone with the text f5',
            'https://media.tenor.com/-WpW7O5gYfwAAAAN/f5.png'),
        # https://tenor.com/view/f5-refresh-gif-12313530608080334610
        Gif('https://media.tenor.com/quJy2SGHLxIAAAAC/f5-refresh.gif', 207, 237,
            'a close up of a person pressing the f5 and f6 keys on a keyboard',
            'https://media.tenor.com/quJy2SGHLxIAAAAN/f5-refresh.png'),
    ],
    'F8': [
        # https://tenor.com/view/the-northman-northman-reasonsimbroke-willem-dafoe-focus-features-gif-24200263
        Gif('https://media.tenor.com/SjDDLeqrgvQAAAAC/the-northman-northman.gif', 463, 498,
            'a man with a beard is in the dark with the words " your fate is set and you cannot escape it " below him',
            'https://media.tenor.com/SjDDLeqrgvQAAAAN/the-northman-northman.png'),
        # https://tenor.com/view/it-was-fate-frances-owens-practical-magic-it-was-destiny-it-was-fortune-gif-2087738783587985599
        Gif('https://media.tenor.com/HPkjXMORaL8AAAAC/it-was-fate-frances-owens.gif', 498, 281,
            'a woman in a hat is holding a glass of wine and the words it was fate are below her',
            'https://media.tenor.com/HPkjXMORaL8AAAAN/it-was-fate-frances-owens.png'),
        # https://tenor.com/view/matrix-morpheus-fate-irony-gif-18666768
        Gif('https://media.tenor.com/ga_qAUIt2MYAAAAC/matrix-morpheus.gif', 498, 206,
            'a man in a suit and tie is sitting in a red chair with the words fate it seems is not without a sense irony',
            'https://media.tenor.com/ga_qAUIt2MYAAAAN/matrix-morpheus.png'),
        # https://tenor.com/view/i-accept-my-fate-branch-trolls-the-beat-goes-on-trolls-whatever-gif-17486159
        Gif('https://media.tenor.com/HnA6fA3wSlUAAAAC/i-accept-my-fate-branch.gif', 498, 280,
            'a troll says i accept my fate in a cartoon',
            'https://media.tenor.com/HnA6fA3wSlUAAAAN/i-accept-my-fate-branch.png'),
        # https://tenor.com/view/kevin-mcgarry-the-wedding-veil-fate-or-coincidence-coincidence-i-think-not-fate-gif-24344150
        Gif('https://media.tenor.com/rWEEUjw5n38AAAAC/kevin-mcgarry-the-wedding-veil.gif', 498, 264,
            'a man and a woman are standing next to each other and the man is asking the woman is this fate or coincidence ?',
            'https://media.tenor.com/rWEEUjw5n38AAAAN/kevin-mcgarry-the-wedding-veil.png'),
        # https://tenor.com/view/do-you-believe-in-fate-liz-lemon-30rock-destiny-meant-to-be-gif-19248733
        Gif('https://media.tenor.com/kXPQLVKdZQAAAAAC/do-you-believe-in-fate-liz-lemon.gif', 498, 280,
            'a woman says do you believe in fate while sitting in a chair',
            'https://media.tenor.com/kXPQLVKdZQAAAAAN/do-you-believe-in-fate-liz-lemon.png'),
        # https://tenor.com/view/no-fate-what-we-make-for-ourselves-terminator-fate-gif-15235320511234298092
        Gif('https://media.tenor.com/0267SOdX0OwAAAAC/no-fate-what-we-make.gif', 400, 170,
            'there is no fate but what we make for ourselves written on a screen',
            'https://media.tenor.com/0267SOdX0OwAAAAN/no-fate-what-we-make.png'),
    ],
    'G7': [
        # https://tenor.com/view/team-business-forum-penguin-discussion-gif-17384746711840006819
        Gif('https://media.tenor.com/8UMHBq1dIqMAAAAC/team-business.gif', 480, 480,
            'a group of penguins are sitting around a table with a logo that says asia fudgey penguins',
            'https://media.tenor.com/8UMHBq1dIqMAAAAN/team-business.png'),
    ],
    'H8': [
        # https://tenor.com/view/haters-gonna-hate-snow-white-gif-27233540
        Gif('https://media.tenor.com/PZYv9Ac-zzAAAAAC/haters-gonna.gif', 498, 356,
            'a snow white cartoon with the words haters gonna hate',
            'https://media.tenor.com/PZYv9Ac-zzAAAAAN/haters-gonna.png'),
    ],
    'I1': [
        # https://tenor.com/view/cat-victory-dance-dancing-i-won-i-won-gif-16867639910987474694
        Gif('https://media.tenor.com/6hXlIWWcJwYAAAAC/cat-victory-dance.gif', 230, 294,
            'a cat with its arms outstretched and the words " i won i won " below it',
            'https://media.tenor.com/6hXlIWWcJwYAAAAN/cat-victory-dance.png'),
        # https://tenor.com/view/thank-you-very-much-gif-7054867177513773657
        Gif('https://media.tenor.com/YefsUdVFalkAAAAC/thank-you.gif', 362, 498,
            'a man in a tutu is jumping in the air and the caption says i won !!!',
            'https://media.tenor.com/YefsUdVFalkAAAAN/thank-you.png'),
    ],
    'I8': [
        # https://tenor.com/view/stuffed-full-food-coma-cat-coma-gif-16630211396194534108
        Gif('https://media.tenor.com/5sphJ3nUAtwAAAAC/stuffed-full.gif', 266, 200,
            "a cat is sitting on the floor with the words `` food coma '' written next to it .",
            'https://media.tenor.com/5sphJ3nUAtwAAAAN/stuffed-full.png'),
        # https://tenor.com/view/hahahahaha-gif-20071417
        Gif('https://media.tenor.com/b6-WzGX0yVUAAAAC/hahahahaha.gif', 498, 385,
            'a cat is sitting on a couch with its eyes closed',
            'https://media.tenor.com/b6-WzGX0yVUAAAAN/hahahahaha.png'),
        # https://tenor.com/view/full-eat-gif-18404888
        Gif('https://media.tenor.com/qZcKRH4wyekAAAAC/full-eat.gif', 490, 498,
            'a cartoon cat is holding a stack of bowls in its paws',
            'https://media.tenor.com/qZcKRH4wyekAAAAN/full-eat.png'),
        # https://tenor.com/view/winnie-the-pooh-tummy-big-tummy-big-belly-stomach-gif-2208656526991178942
        Gif('https://media.tenor.com/Hqa5aMooPL4AAAAC/winnie-the-pooh-tummy.gif', 498, 281,
            'a cartoon of winnie the pooh standing in front of a door with the words " our bellies are full "',
            'https://media.tenor.com/Hqa5aMooPL4AAAAN/winnie-the-pooh-tummy.png'),
        # https://tenor.com/view/winnie-the-pooh-hungry-yummy-nom-nom-hangry-gif-10949881483015304725
        Gif('https://media.tenor.com/l_XLMZ_BNhUAAAAC/winnie-the-pooh-hungry.gif', 498, 498,
            'a cartoon of winnie the pooh sitting at a table with a bowl of food and a spoon',
            'https://media.tenor.com/l_XLMZ_BNhUAAAAN/winnie-the-pooh-hungry.png'),
        # https://tenor.com/view/i-just-ate-jeff-the-six-i-just-finished-my-food-im-done-eating-gif-23160653
        Gif('https://media.tenor.com/N3aTkbfL9r0AAAAC/i-just-ate-jeff.gif', 498, 498,
            'a man wearing a plaid shirt and a hat says " i just ate "',
            'https://media.tenor.com/N3aTkbfL9r0AAAAN/i-just-ate-jeff.png'),
        # https://tenor.com/view/it-was-okay-i-ate-way-too-much-person-human-appliance-room-gif-3860583304854544363
        Gif('https://media.tenor.com/NZOMD7-on-sAAAAC/it-was-okay-i-ate-way-too-much-person.gif', 360, 362,
            "a man is standing in a kitchen holding a jacket and saying `` it was okay , i ate way too much ''",
            'https://media.tenor.com/NZOMD7-on-sAAAAN/it-was-okay-i-ate-way-too-much-person.png'),
    ],
    'K2': [
        # https://tenor.com/view/climbing-crux-subo-gif-15193028
        Gif('https://media.tenor.com/xERfJnF7wLEAAAAC/climbing-crux.gif', 371, 498,
            'a man wearing a helmet is climbing up a large rock',
            'https://media.tenor.com/xERfJnF7wLEAAAAN/climbing-crux.png'),
        # https://tenor.com/view/climb-baby-gif-8193900
        Gif('https://media.tenor.com/JJmbOSLEZ84AAAAC/climb-baby.gif', 200, 192,
            'a man is helping a child climb a climbing wall',
            'https://media.tenor.com/JJmbOSLEZ84AAAAN/climb-baby.png'),
        # https://tenor.com/view/mountain-snow-gif-6173153
        Gif('https://media.tenor.com/ZnAmY9fwlK8AAAAC/mountain-snow.gif', 350, 196,
            'a snowy mountain covered in snow with a blue sky in the background',
            'https://media.tenor.com/ZnAmY9fwlK8AAAAN/mountain-snow.png'),
        # https://tenor.com/view/bye4now-much-respect-much-love-gif-20127241
        Gif('https://media.tenor.com/K66AFUgZFawAAAAC/bye4now-much-respect.gif', 455, 498,
            'a map of a snowy mountain with the labels k2 861m bottleneck 821m and c4 shoulder 8000m',
            'https://media.tenor.com/K66AFUgZFawAAAAN/bye4now-much-respect.png'),
    ],
    'K9': [
        # https://tenor.com/view/husky-siberian-dog-cody-woof-gif-10159125698214328944
        Gif('https://media.tenor.com/jPx2_0abenAAAAAC/husky-siberian.gif', 200, 294,
            'a husky dog is sitting in a living room and looking at the camera with the words woof written on it .',
            'https://media.tenor.com/jPx2_0abenAAAAAN/husky-siberian.png'),
        # https://tenor.com/view/top-dog-terry-woof-woof-terry-crews-brooklyn-nine-nine-top-dog-gif-22686721
        Gif('https://media.tenor.com/HXwo4UIUMQoAAAAC/top-dog-terry-woof-woof.gif', 498, 282,
            'a man in a green striped shirt and tie is sitting in front of binders with the word police on them',
            'https://media.tenor.com/HXwo4UIUMQoAAAAN/top-dog-terry-woof-woof.png'),
        # https://tenor.com/view/pet-dog-gif-1353073961338598642
        Gif('https://media.tenor.com/EscVmVRq9PIAAAAC/pet-dog.gif', 498, 498,
            "a person is petting a white dog 's head with the words `` good boy '' written above it .",
            'https://media.tenor.com/EscVmVRq9PIAAAAN/pet-dog.png'),
        # https://tenor.com/view/dog-police-cool-gif-13792341
        Gif('https://media.tenor.com/3e1spjlHXCUAAAAC/dog-police.gif', 398, 498,
            'a black police car with keep away written on it',
            'https://media.tenor.com/3e1spjlHXCUAAAAN/dog-police.png'),
        # https://tenor.com/view/randy-police-dog-dogs-funny-bruh-gif-1071545519300973120
        Gif('https://media.tenor.com/Dt7k-PaYkkAAAAAC/randy-police-dog.gif', 379, 498,
            'a dog on a leash with a person standing behind it wearing nike shoes',
            'https://media.tenor.com/Dt7k-PaYkkAAAAAN/randy-police-dog.png'),
        # https://tenor.com/view/siren-borzoi-siren-dog-alarm-dog-dog-with-siren-on-head-dog-with-siren-gif-9095359937690691350
        Gif('https://media.tenor.com/fjk1rI5fZxYAAAAC/siren-borzoi-siren-dog.gif', 401, 498,
            'a painting of a sheep with its mouth open and a red light on its head',
            'https://media.tenor.com/fjk1rI5fZxYAAAAN/siren-borzoi-siren-dog.png'),
        # https://tenor.com/view/police-officer-read-the-children-gif-705536330556169528
        Gif('https://media.tenor.com/CcqRjfbu3TgAAAAC/police-officer.gif', 305, 498,
            'a cartoon dog wearing a police uniform is looking at a cell phone',
            'https://media.tenor.com/CcqRjfbu3TgAAAAN/police-officer.png'),
        # https://tenor.com/view/awww-cute-dog-exercise-gif-22954811
        Gif('https://media.tenor.com/CrNwXVumZcQAAAAC/awww-cute.gif', 498, 455,
            'two police officers are doing push ups in a hallway with a dog',
            'https://media.tenor.com/CrNwXVumZcQAAAAN/awww-cute.png'),
        # https://tenor.com/view/police-cop-dog-go-stay-in-the-car-gif-14632587
        Gif('https://media.tenor.com/ciwNADNGRlkAAAAC/police-cop.gif', 498, 364,
            'a police officer is walking a dog on a leash in a parking lot',
            'https://media.tenor.com/ciwNADNGRlkAAAAN/police-cop.png'),
        # https://tenor.com/view/puppy-cops-cop-police-car-gif-26757982
        Gif('https://media.tenor.com/NlZJSgEszvEAAAAC/puppy-cops.gif', 354, 498,
            'Puppy Cops GIF',
            'https://media.tenor.com/NlZJSgEszvEAAAAN/puppy-cops.png'),
    ],
    'L7': [
        # https://tenor.com/view/mib-men-in-black-be-there-or-be-square-will-smith-gif-27451609
        Gif('https://media.tenor.com/T-ShBIOQ_XYAAAAC/mib-men-in-black-be-there-or-be-square-will-smith.gif', 498, 280,
            'a man in a suit and tie is pointing at something with the words be there written on the bottom',
            'https://media.tenor.com/T-ShBIOQ_XYAAAAN/mib-men-in-black-be-there-or-be-square-will-smith.png'),
        # https://tenor.com/view/zooey-deschanel-new-girl-awkward-smile-gif-11006784
        Gif('https://media.tenor.com/OfKbqUg8HfYAAAAC/zooey-deschanel-new-girl.gif', 220, 206,
            "a woman wearing glasses is making a funny face and the words `` b there or b square '' are behind her .",
            'https://media.tenor.com/OfKbqUg8HfYAAAAN/zooey-deschanel-new-girl.png'),
        # https://tenor.com/view/l7-heavy-metal-alternative-music-90s-grunge-gif-21233184
        Gif('https://media.tenor.com/IUqKiSWl-okAAAAC/l7-heavy-metal.gif', 498, 498,
            'a cube made up of pink circles with the letter l on it',
            'https://media.tenor.com/IUqKiSWl-okAAAAN/l7-heavy-metal.png'),
        # https://tenor.com/view/the-sandlot-l7-weenie-sqaure-the-sandlot-weenie-squints-gif-4415951609597296801
        Gif('https://media.tenor.com/PUicl5tcgKEAAAAC/the-sandlot-l7-weenie.gif', 300, 200,
            'a group of boys are standing in a grassy field and one of them is wearing a ny hat',
            'https://media.tenor.com/PUicl5tcgKEAAAAN/the-sandlot-l7-weenie.png'),
    ],
    'L8': [
        # https://tenor.com/view/ghostbusters-better-late-than-never-cheech-cheech-marin-gif-22411159
        Gif('https://media.tenor.com/kbN9znzlGfwAAAAC/ghostbusters-better-late-than-never.gif', 498, 284,
            'two men looking at each other with the words better late than never',
            'https://media.tenor.com/kbN9znzlGfwAAAAN/ghostbusters-better-late-than-never.png'),
        # https://tenor.com/view/pretty-looking-good-chin-up-marie-the-aristocats-gif-12648739
        Gif('https://media.tenor.com/2nlztLDUcGwAAAAC/pretty-looking-good.gif', 486, 302,
            "a cartoon of a cat with the words `` always late but worth the wait '' written below it .",
            'https://media.tenor.com/2nlztLDUcGwAAAAN/pretty-looking-good.png'),
        # https://tenor.com/view/steven-he-you-are-late-gif-24245822
        Gif('https://media.tenor.com/aEmPZhAB00MAAAAC/steven-he-you-are-late.gif', 498, 278,
            'a man in a suit and a red shirt says you are late',
            'https://media.tenor.com/aEmPZhAB00MAAAAN/steven-he-you-are-late.png'),
        # https://tenor.com/view/running-a-bit-late-running-late-i'm-running-late-running-a-bit-late-aaron-grahlman-running-a-bit-late-red-beard-insights-gif-17573747008143849381
        Gif('https://media.tenor.com/8-J9y1D_d6UAAAAC/running-a-bit-late-running-late.gif', 399, 498,
            'a man in a blue shirt is sitting in a car with the words running a bit late behind him',
            'https://media.tenor.com/8-J9y1D_d6UAAAAN/running-a-bit-late-running-late.png'),
        # https://tenor.com/view/rabbit-alice-in-wonderland-the-white-rabbit-look-at-this-time-is-ticking-gif-2155693353897032156
        Gif('https://media.tenor.com/HeqPrxuz-dwAAAAC/rabbit-alice-in-wonderland.gif', 498, 498,
            'a white rabbit in a blue jacket is standing in the grass with the words " you \'re late you \'re late " above it',
            'https://media.tenor.com/HeqPrxuz-dwAAAAN/rabbit-alice-in-wonderland.png'),
        # https://tenor.com/view/look-at-the-time-its-late-cogsworth-beauty-and-the-beast-disney-gif-26261664
        Gif('https://media.tenor.com/3vHrbV9ri-UAAAAC/look-at-the-time-its-late.gif', 498, 445,
            'a cartoon clock with the words oh my look at the time below it',
            'https://media.tenor.com/3vHrbV9ri-UAAAAN/look-at-the-time-its-late.png'),
        # https://tenor.com/view/lord-of-the-rings-gandalf-a-wizard-is-never-late-frodo-baggins-fotr-the-lord-of-the-rings-lord-of-the-rings-movie-a-wizard-is-never-late-frodo-baggins-gif-7312855968718053167
        Gif('https://media.tenor.com/ZXx7wiUI3y8AAAAC/lord-of-the-rings-gandalf-a-wizard-is-never-late-frodo-baggins-fotr-the-lord-of-the-rings.gif', 498, 375,
            'a man with curly hair says " you \'re late " in front of trees',
            'https://media.tenor.com/ZXx7wiUI3y8AAAAN/lord-of-the-rings-gandalf-a-wizard-is-never-late-frodo-baggins-fotr-the-lord-of-the-rings.png'),
        # https://tenor.com/view/funny-animals-dogs-cute-teddy-bear-adorable-gif-14702242220530868946
        Gif('https://media.tenor.com/zAjbZ1x-ItIAAAAC/funny-animals-dogs.gif', 400, 414,
            'a dog wearing a teddy bear costume is running down a hallway with the caption " better late than never "',
            'https://media.tenor.com/zAjbZ1x-ItIAAAAN/funny-animals-dogs.png'),
    ],
    'M8': [
        # https://tenor.com/view/tip-hat-jack-sparrow-gif-2848125858977036927
        Gif('https://media.tenor.com/J4aTYPPuOn8AAAAC/tip-hat-jack-sparrow.gif', 463, 498,
            'a man in a pirate hat with the words thanks mate on the bottom',
            'https://media.tenor.com/J4aTYPPuOn8AAAAN/tip-hat-jack-sparrow.png'),
        # https://tenor.com/view/kangaroo-australia-gif-5569301945329905539
        Gif('https://media.tenor.com/TUoinKJH74MAAAAC/kangaroo-australia.gif', 355, 498,
            'a kangaroo is looking at the camera with the words " good day mate " below it',
            'https://media.tenor.com/TUoinKJH74MAAAAN/kangaroo-australia.png'),
        # https://tenor.com/view/steve-irwin-gif-1954951237093602290
        Gif('https://media.tenor.com/GyFhytgss_IAAAAC/steve-irwin.gif', 352, 240,
            'a man is standing next to a body of water with the words yeah mate written on the bottom .',
            'https://media.tenor.com/GyFhytgss_IAAAAN/steve-irwin.png'),
        # https://tenor.com/view/chess-checkmate-checkmate-chess-chess-check-mate-independence-day-chess-independence-day-checkmate-gif-15030758237643481254
        Gif('https://media.tenor.com/0Jf6-xOEIKYAAAAC/chess-checkmate-checkmate-chess.gif', 358, 200,
            'a person is playing a game of chess with a king and queen on a chess board',
            'https://media.tenor.com/0Jf6-xOEIKYAAAAN/chess-checkmate-checkmate-chess.png'),
        # https://tenor.com/view/madagascar-i-believe-thats-checkmate-checkmate-chess-escape2africa-gif-25128051
        Gif('https://media.tenor.com/UcrLG-3g0mEAAAAC/madagascar-i-believe-thats-checkmate.gif', 498, 278,
            "two stuffed monkeys are playing chess and one of them is saying i believe that 's checkmate .",
            'https://media.tenor.com/UcrLG-3g0mEAAAAN/madagascar-i-believe-thats-checkmate.png'),
    ],
    'N2': [
        # https://tenor.com/view/diving-in-swimming-pose-funny-gif-12454090
        Gif('https://media.tenor.com/_O42DEkjg-MAAAAC/diving-in.gif', 498, 280,
            'a man jumps off a diving board in front of a citroen banner',
            'https://media.tenor.com/_O42DEkjg-MAAAAN/diving-in.png'),
        # https://tenor.com/view/cliff-jumping-dive-in-diving-front-flip-fail-army-gif-14793998
        Gif('https://media.tenor.com/cS5inq7Yrt0AAAAC/cliff-jumping-dive-in.gif', 272, 498,
            'a shirtless man stands on a rocky cliff overlooking the ocean with failarmy written on the bottom',
            'https://media.tenor.com/cS5inq7Yrt0AAAAN/cliff-jumping-dive-in.png'),
        # https://tenor.com/view/lets-head-into-the-woods-tanner-jonah-rashid-the-squad-lets-go-gif-16515463
        Gif('https://media.tenor.com/rDk5STR9LlcAAAAC/lets-head-into-the-woods-tanner.gif', 498, 280,
            "a cartoon of a man holding a gun and the words let 's head into the woods",
            'https://media.tenor.com/rDk5STR9LlcAAAAN/lets-head-into-the-woods-tanner.png'),
        # https://tenor.com/view/the-producers-producers-in-too-deep-getting-in-too-deep-too-deep-gif-2128359328354658162
        Gif('https://media.tenor.com/HYlziFj353IAAAAC/the-producers-producers.gif', 483, 185,
            'two men in suits and hats are sitting next to each other .',
            'https://media.tenor.com/HYlziFj353IAAAAN/the-producers-producers.png'),
        # https://tenor.com/view/chubby-chubby-cat-stuck-door-pet-door-gif-13453670303451492539
        Gif('https://media.tenor.com/urUJ3EJysLsAAAAC/chubby-chubby-cat.gif', 330, 260,
            "a cat is coming out of a cat door and says `` can my cats move in too ? ''",
            'https://media.tenor.com/urUJ3EJysLsAAAAN/chubby-chubby-cat.png'),
        # https://tenor.com/view/count-me-in-count-me-in-too-ill-join-join-joining-gif-14148167
        Gif('https://media.tenor.com/v4sSbbaGrYcAAAAC/count-me-in-count-me-in-too.gif', 480, 268,
            'a man in a cowboy hat is pointing at the camera with the words count me in too behind him',
            'https://media.tenor.com/v4sSbbaGrYcAAAAN/count-me-in-count-me-in-too.png'),
        # https://tenor.com/view/sum-41-im-in-too-deep-band-singing-gif-12238380
        Gif('https://media.tenor.com/4O5LsXd0TAQAAAAC/sum-41.gif', 498, 308,
            'a man singing into a microphone with the words " cause i \'m in too deep " above him',
            'https://media.tenor.com/4O5LsXd0TAQAAAAN/sum-41.png'),
        # https://tenor.com/view/anakin-star-wars-avlyr-rots-gif-26788417
        Gif('https://media.tenor.com/VWK8VmIhxV4AAAAC/anakin-star-wars.gif', 498, 272,
            'a close up of a man with the words " we \'re coming in too hot " above him',
            'https://media.tenor.com/VWK8VmIhxV4AAAAN/anakin-star-wars.png'),
    ],
    'O2': [
        # https://tenor.com/view/hyperventilate-can't-breathe-hyperventilation-tbbt-sheldon-gif-4647472622702372788
        Gif('https://media.tenor.com/QH8juhuHJ7QAAAAC/hyperventilate-can%27t-breathe.gif', 498, 374,
            'a man in a green shirt is eating a sandwich next to a lamp and a can of soda',
            'https://media.tenor.com/QH8juhuHJ7QAAAAN/hyperventilate-can%27t-breathe.png'),
        # https://tenor.com/view/dont-forget-to-breathe-very-important-mr-miyagi-daniel-larusso-daniel-san-gif-24814711
        Gif('https://media.tenor.com/esaKkQRnu3QAAAAC/dont-forget-to-breathe-very-important.gif', 498, 278,
            'two men standing next to each other with one wearing a headband that says karate',
            'https://media.tenor.com/esaKkQRnu3QAAAAN/dont-forget-to-breathe-very-important.png'),
        # https://tenor.com/view/dear-god-breaking-news-air-gif-4166512769552765465
        Gif('https://media.tenor.com/OdJtSe1SUhkAAAAC/dear-god-breaking-news.gif', 456, 300,
            'live breaking news oxygen found in the air with a blue sky in the background',
            'https://media.tenor.com/OdJtSe1SUhkAAAAN/dear-god-breaking-news.png'),
        # https://tenor.com/view/constel-chemistry-in-action-constel-chemistry-in-action-phases-of-matter-sugar-cane-gif-6170175507986970355
        Gif('https://media.tenor.com/VaDd7vtg9vMAAAAC/constel-chemistry-in-action.gif', 480, 360,
            'a white circle with the letter o and the number 2 on it is surrounded by green grass .',
            'https://media.tenor.com/VaDd7vtg9vMAAAAN/constel-chemistry-in-action.png'),
    ],
    'O4': [
        # https://tenor.com/view/ross-ross-geller-friends-for-crying-out-loud-annoyed-gif-20320657
        Gif('https://media.tenor.com/oOC31ODbDPoAAAAC/ross-ross-geller.gif', 498, 379,
            "a man in a suit and tie is saying `` oh , for crying out loud '' .",
            'https://media.tenor.com/oOC31ODbDPoAAAAN/ross-ross-geller.png'),
        # https://tenor.com/view/deirdre-shouting-oh-for-goodness-sake-with-ken-in-the-background-facepalming-coronation-street-corrie-deirdre-barlow-deirdre-gif-27534356
        Gif('https://media.tenor.com/kbreF116fXUAAAAC/deirdre-shouting-oh-for-goodness-sake-with-ken-in-the-background-facepalming-coronation-street.gif', 498, 267,
            'a man and a woman are sitting next to each other and the woman is saying " oh for goodness sake "',
            'https://media.tenor.com/kbreF116fXUAAAAN/deirdre-shouting-oh-for-goodness-sake-with-ken-in-the-background-facepalming-coronation-street.png'),
        # https://tenor.com/view/oh-for-the-love-of-pete-linda-stotch-south-park-s15e6-city-sushi-gif-23108376
        Gif('https://media.tenor.com/-Zn3b625Sh0AAAAC/oh-for-the-love-of-pete-linda-stotch.gif', 498, 498,
            'a cartoon of a woman standing on stairs with the words oh for the love of pete',
            'https://media.tenor.com/-Zn3b625Sh0AAAAN/oh-for-the-love-of-pete-linda-stotch.png'),
        # https://tenor.com/view/shocked-oh-for-real-gif-10349185
        Gif('https://media.tenor.com/Yl1f-7GCfb0AAAAC/shocked-oh-for-real.gif', 398, 224,
            "a man in a suit and tie is making a funny face and saying `` oh , for real ? ''",
            'https://media.tenor.com/Yl1f-7GCfb0AAAAN/shocked-oh-for-real.png'),
        # https://tenor.com/view/samduvet-hoodact-slangmix-tryingtonottalkproper-awkwardflirt-gif-17774594811670100690
        Gif('https://media.tenor.com/9qwLzrAY-tIAAAAC/samduvet-hoodact.gif', 288, 288,
            'a man with a surprised look on his face says oh for real',
            'https://media.tenor.com/9qwLzrAY-tIAAAAN/samduvet-hoodact.png'),
        # https://tenor.com/view/snoop-dogg-fo-sho-agree-gif-18036527
        Gif('https://media.tenor.com/6a8Dbrn21wsAAAAC/snoop-dogg-fo-sho.gif', 498, 264,
            "snoop dogg is wearing a top hat and bow tie and says `` oh fo sho '' .",
            'https://media.tenor.com/6a8Dbrn21wsAAAAN/snoop-dogg-fo-sho.png'),
    ],
    'R2': [
        # https://tenor.com/view/star-wars-r2d2-beeps-provocatively-annoying-gif-4059356
        Gif('https://media.tenor.com/fQGSB9AlbrAAAAAC/star-wars-r2d2.gif', 498, 249,
            'r2d2 from star wars says beeps provocatively in front of a door',
            'https://media.tenor.com/fQGSB9AlbrAAAAAN/star-wars-r2d2.png'),
        # https://tenor.com/view/c3po-confused-r2d2-star-wars-wondering-gif-9827843
        Gif('https://media.tenor.com/PLTIsy02zDIAAAAC/c3po-confused.gif', 331, 498,
            'r2d2 and c3p0 are standing next to each other',
            'https://media.tenor.com/PLTIsy02zDIAAAAN/c3po-confused.png'),
        # https://tenor.com/view/scream-gif-14892509196082257073
        Gif('https://media.tenor.com/zqzSNb64nLEAAAAC/scream.gif', 448, 252,
            'r2d2 from star wars is screaming while walking in a room',
            'https://media.tenor.com/zqzSNb64nLEAAAAN/scream.png'),
        # https://tenor.com/view/happy-rocking-r2d2-star-wars-artoo-gif-15352285
        Gif('https://media.tenor.com/J5WWrfXw5swAAAAC/happy-rocking.gif', 498, 216,
            'a r2d2 robot from star wars is standing next to a statue of a man in a suit .',
            'https://media.tenor.com/J5WWrfXw5swAAAAN/happy-rocking.png'),
        # https://tenor.com/view/r2d2-same-tired-star-wars-gif-13888503
        Gif('https://media.tenor.com/Pfka84pPO6sAAAAC/r2d2-same.gif', 160, 160,
            'a r2d2 robot from star wars is standing in the dirt near a rock .',
            'https://media.tenor.com/Pfka84pPO6sAAAAN/r2d2-same.png'),
        # https://tenor.com/view/we-got-them-we-got-em-anakin-skywalker-star-wars-hayden-christensen-gif-26313549
        Gif('https://media.tenor.com/zMUyXKQDqF4AAAAC/we-got-them-we-got-em.gif', 498, 284,
            "a man wearing a helmet and a headset says we got ' em r2",
            'https://media.tenor.com/zMUyXKQDqF4AAAAN/we-got-them-we-got-em.png'),
        # https://tenor.com/view/sesame-street-star-wars-big-bird-c3po-r2d2-gif-18860063
        Gif('https://media.tenor.com/pmB4W3skUiAAAAAC/sesame-street-star-wars.gif', 498, 401,
            'sesame street characters big bird and r2d2 are standing next to each other on a street',
            'https://media.tenor.com/pmB4W3skUiAAAAAN/sesame-street-star-wars.png'),
        # https://tenor.com/view/r2-r2d2-star-wars-c3po-r2hasbeenknowntomakemistakes-gif-18132799739697614715
        Gif('https://media.tenor.com/-6SlSqP4z3sAAAAC/r2-r2d2.gif', 498, 245,
            'r2 has been known to make mistakes from time to time in a star wars scene',
            'https://media.tenor.com/-6SlSqP4z3sAAAAN/r2-r2d2.png'),
    ],
    'T2': [
        # https://tenor.com/view/exterminador-do-futuro-gif-20118743
        Gif('https://media.tenor.com/cDcZ-eJLH3wAAAAC/exterminador-do.gif', 498, 317,
            'arnold schwarzenegger wearing sunglasses says " i \'ll be back "',
            'https://media.tenor.com/cDcZ-eJLH3wAAAAN/exterminador-do.png'),
        # https://tenor.com/view/peace-out-peace-sign-peace-ice-age-eddie-gif-5709403593623506105
        Gif('https://media.tenor.com/TzvgUZVEjLkAAAAC/peace-out-peace-sign.gif', 498, 498,
            "a cartoon monkey is standing on its hind legs with the words `` i 'll be back '' written on the bottom .",
            'https://media.tenor.com/TzvgUZVEjLkAAAAN/peace-out-peace-sign.png'),
    ],
    'U1': [
        # https://tenor.com/view/the-goon-win-you-won-willy-wonka-oompa-loompa-fc-gif-14046847
        Gif('https://media.tenor.com/QwyDTN_0AfAAAAAC/the-goon-win.gif', 480, 270,
            'a man in a purple vest and bow tie is smiling and saying you won .',
            'https://media.tenor.com/QwyDTN_0AfAAAAAN/the-goon-win.png'),
        # https://tenor.com/view/holiday-touchdown-holiday-touchdown-a-chiefs-love-story-tyler-hynes-hynies-you-won-gif-10147695455717382322
        Gif('https://media.tenor.com/jNPbQI7hWLIAAAAC/holiday-touchdown-holiday-touchdown-a-chiefs-love-story.gif', 498, 275,
            "a man with a beard is standing in front of a wall with jerseys hanging on it and says `` you won '' .",
            'https://media.tenor.com/jNPbQI7hWLIAAAAN/holiday-touchdown-holiday-touchdown-a-chiefs-love-story.png'),
        # https://tenor.com/view/sean-astin-tcb-tin-can-bros-wayward-guide-untrained-eye-gif-21539487
        Gif('https://media.tenor.com/ye6fKY95RkcAAAAC/sean-astin-tcb.gif', 498, 331,
            'a man in a suit says " you won you did it " in front of a window',
            'https://media.tenor.com/ye6fKY95RkcAAAAN/sean-astin-tcb.png'),
        # https://tenor.com/view/tyler-hynes-falling-for-you-you-win-you-win-this-one-gif-18314248
        Gif('https://media.tenor.com/4NWj_bMKm9QAAAAC/tyler-hynes-falling-for-you.gif', 498, 283,
            'a man says you win this one in front of a sign that says hallmark channel',
            'https://media.tenor.com/4NWj_bMKm9QAAAAN/tyler-hynes-falling-for-you.png'),
    ],
    'U2': [
        # https://tenor.com/view/u2-gif-11158790955542067219
        Gif('https://media.tenor.com/mtv9QJPtOBMAAAAC/u2.gif', 498, 373,
            'a man wearing sunglasses is screaming with his mouth open and the word u2 written on his face .',
            'https://media.tenor.com/mtv9QJPtOBMAAAAN/u2.png'),
        # https://tenor.com/view/u2-i-still-havent-found-what-im-looking-for-bono-80s-music-las-vegas-gif-19614371
        Gif('https://media.tenor.com/NtU-YGH4DxEAAAAC/u2-i-still-havent-found-what-im-looking-for.gif', 498, 476,
            "a man is standing in front of a city street at night with a sign that says i still haven 't found",
            'https://media.tenor.com/NtU-YGH4DxEAAAAN/u2-i-still-havent-found-what-im-looking-for.png'),
        # https://tenor.com/view/with-or-without-you-singing-performing-im-going-im-leaving-gif-13947814
        Gif('https://media.tenor.com/6od5c7UUDfEAAAAC/with-or-without-you-singing.gif', 448, 256,
            'a man singing into a microphone with the words with or without you written below him',
            'https://media.tenor.com/6od5c7UUDfEAAAAN/with-or-without-you-singing.png'),
        # https://tenor.com/view/planes-flying-gif-8911987
        Gif('https://media.tenor.com/HXqY5HtdbO8AAAAC/planes-flying.gif', 274, 184,
            'a black airplane with the letters baa on its tail',
            'https://media.tenor.com/HXqY5HtdbO8AAAAN/planes-flying.png'),
        # https://tenor.com/view/dance-party-dragon-lady-u2-blackplane-spy-gif-4300069995499101143
        Gif('https://media.tenor.com/O6zq4M8KG9cAAAAC/dance-party-dragon-lady.gif', 498, 281,
            'an advertisement for u-2 dance party shows a plane flying over a desert',
            'https://media.tenor.com/O6zq4M8KG9cAAAAN/dance-party-dragon-lady.png'),
    ],
    'U8': [
        # https://tenor.com/view/ate-it-all-in-one-bite-spongebob-sponge-bob-ate-it-all-squidward-ate-it-all-in-one-bite-gif-9593916011418852498
        Gif('https://media.tenor.com/hSRvyBmNnJIAAAAC/ate-it-all-in-one-bite-spongebob-sponge-bob-ate-it-all.gif', 400, 300,
            'squidward from spongebob squarepants is standing next to spongebob',
            'https://media.tenor.com/hSRvyBmNnJIAAAAN/ate-it-all-in-one-bite-spongebob-sponge-bob-ate-it-all.png'),
        # https://tenor.com/view/eating-burger-scooby-doo-binge-eating-food-gif-3571621
        Gif('https://media.tenor.com/yqqTsUputbEAAAAC/eating-burger.gif', 499, 372,
            'a cartoon character is eating a hamburger with his mouth open',
            'https://media.tenor.com/yqqTsUputbEAAAAN/eating-burger.png'),
    ],
    'V8': [
        # https://tenor.com/view/girl-car-drive-thug-life-gif-18972601
        Gif('https://media.tenor.com/qmC7tgNE57QAAAAC/girl-car.gif', 498, 329,
            'a little boy is driving a red toy car down the street .',
            'https://media.tenor.com/qmC7tgNE57QAAAAN/girl-car.png'),
        # https://tenor.com/view/fast-street-racing-muscle-car-race-car-cars-gif-4550935
        Gif('https://media.tenor.com/FKZHV97zKHkAAAAC/fast-street-racing.gif', 498, 192,
            'a dodge charger is driving down a street next to another car with a license plate that says california',
            'https://media.tenor.com/FKZHV97zKHkAAAAN/fast-street-racing.png'),
        # https://tenor.com/view/classic-cars-colorful-cars-gif-16778789
        Gif('https://media.tenor.com/2V3-F0ycTiMAAAAC/classic-cars.gif', 498, 373,
            'a red ss car is parked in a grassy field',
            'https://media.tenor.com/2V3-F0ycTiMAAAAN/classic-cars.png'),
        # https://tenor.com/view/ford-mustang-john-wick-john-wick-chapter2-mustang-ford-gif-19099968
        Gif('https://media.tenor.com/NtJMofiCszwAAAAC/ford-mustang-john-wick.gif', 498, 174,
            'a black and white photo of a mustang driving down a road .',
            'https://media.tenor.com/NtJMofiCszwAAAAN/ford-mustang-john-wick.png'),
        # https://tenor.com/view/pontiac-firebird-trans-am-car-cars-muscle-cars-gif-16339566
        Gif('https://media.tenor.com/NpV8qd0OJTcAAAAC/pontiac-firebird-trans-am.gif', 498, 361,
            'a black car with an eagle on the hood is driving through a cloud of smoke',
            'https://media.tenor.com/NpV8qd0OJTcAAAAN/pontiac-firebird-trans-am.png'),
        # https://tenor.com/view/v8-fruit-vegetables-veggies-gif-19853809
        Gif('https://media.tenor.com/YebN7b_wsSIAAAAC/v8-fruit.gif', 498, 457,
            'a sliced tomato with a v8 logo on the bottom right',
            'https://media.tenor.com/YebN7b_wsSIAAAAN/v8-fruit.png'),
    ],
    'W2': [
        # https://tenor.com/view/income-tax-tax-taxes-gif-11011288
        Gif('https://media.tenor.com/-Hk-E5QIaMkAAAAC/income-tax-tax.gif', 498, 298,
            'a cartoon of a lion and a snake with the words taxes written on the bottom',
            'https://media.tenor.com/-Hk-E5QIaMkAAAAN/income-tax-tax.png'),
    ],
    'W8': [
        # https://tenor.com/view/psych-shawn-shawn-spencer-james-roday-wait-gif-8535911
        Gif('https://media.tenor.com/-kVddMMzOU4AAAAC/psych-shawn.gif', 498, 280,
            'a man in a brown jacket says waitforiiiiiit',
            'https://media.tenor.com/-kVddMMzOU4AAAAN/psych-shawn.png'),
        # https://tenor.com/view/wait-for-it-dante-jason-momoa-fast-x-here-it-comes-gif-17341989688579725872
        Gif('https://media.tenor.com/8KsfvW5IGjAAAAAC/wait-for-it-dante.gif', 498, 281,
            'a man with long hair and a beard is holding a cell phone and says wait for it',
            'https://media.tenor.com/8KsfvW5IGjAAAAAN/wait-for-it-dante.png'),
        # https://tenor.com/view/i'll-wait-patiently-oh-i-will-wait-oh-yes-i-will-man-pulling-out-camp-chair-to-wait-gif-10342075144048338565
        Gif('https://media.tenor.com/j4ZujIFl5oUAAAAC/i%27ll-wait-patiently.gif', 220, 272,
            'a man is walking down a hill with a camera in his hand .',
            'https://media.tenor.com/j4ZujIFl5oUAAAAN/i%27ll-wait-patiently.png'),
    ],
    'F16': [
        # https://tenor.com/view/planes-flying-pilot-gif-8911972
        Gif('https://media.tenor.com/oiuzU4hvgawAAAAC/planes-flying.gif', 360, 202,
            'a pilot is flying a fighter jet in the air .',
            'https://media.tenor.com/oiuzU4hvgawAAAAN/planes-flying.png'),
        # https://tenor.com/view/f-16-greek-aegaen-ghost-haf-hellenic-air-force-gif-18162525417811219348
        Gif('https://media.tenor.com/_A5Ao2ikE5QAAAAC/f-16-greek.gif', 498, 281,
            'a fighter jet flies through a cloudy blue sky with a flag in the cockpit',
            'https://media.tenor.com/_A5Ao2ikE5QAAAAN/f-16-greek.png'),
        # https://tenor.com/view/f-16-low-speed-airbus-a320-haf-aviation-gif-4626336886251800342
        Gif('https://media.tenor.com/QDQM4vxTRxYAAAAC/f-16-low-speed.gif', 329, 329,
            'a plane with the letter a on the tail is flying in the sky',
            'https://media.tenor.com/QDQM4vxTRxYAAAAN/f-16-low-speed.png'),
    ],
    'F15': [
        # https://tenor.com/view/jet-gif-9650550
        Gif('https://media.tenor.com/hMYch_pVRzMAAAAC/jet.gif', 450, 252,
            'a fighter jet is flying in a clear blue sky .',
            'https://media.tenor.com/hMYch_pVRzMAAAAN/jet.png'),
        # https://tenor.com/view/jet-gif-22100461
        Gif('https://media.tenor.com/ScRV8TBywFsAAAAC/jet.gif', 498, 278,
            'a fighter jet is flying in the dark with smoke coming out of its tail',
            'https://media.tenor.com/ScRV8TBywFsAAAAN/jet.png'),
        # https://tenor.com/view/owl-sector-jets-gif-18290196
        Gif('https://media.tenor.com/rS3hypKvY1UAAAAC/owl-sector-jets.gif', 498, 225,
            'a fighter jet is flying over a mountainous area',
            'https://media.tenor.com/rS3hypKvY1UAAAAN/owl-sector-jets.png'),
        # https://tenor.com/view/f-16-pilot-thumps-up-to-mirage-2000-dash-5-f-16-block-52-plus-jhmcs-cfts-hellenic-air-force-gif-12188441806535471904
        Gif('https://media.tenor.com/qSYLPvQRMyAAAAAC/f-16-pilot-thumps-up-to-mirage-2000-dash-5-f-16-block-52-plus.gif', 498, 281,
            'a man wearing a helmet and goggles is flying a fighter jet over the ocean',
            'https://media.tenor.com/qSYLPvQRMyAAAAAN/f-16-pilot-thumps-up-to-mirage-2000-dash-5-f-16-block-52-plus.png'),
    ],
    'CHECK': [
        # https://tenor.com/view/check-yourself-before-you-wreck-yourself-ice-cube-gif-14762398
        Gif('https://media.tenor.com/pdaP02h9Z_EAAAAC/check-yourself-before-you-wreck-yourself-ice-cube.gif', 498, 278,
            'ice cube says check yourself before you wreck yourself in a prison cell',
            'https://media.tenor.com/pdaP02h9Z_EAAAAN/check-yourself-before-you-wreck-yourself-ice-cube.png'),
    ],
}
