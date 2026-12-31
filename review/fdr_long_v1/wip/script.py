# narration beats: key -> list of sentences (spoken by Fraser clone)
S = [
("H1",["Those words took about six minutes to say. They carried more than one hundred and thirty million Americans into the Second World War."]),
("H2",["The man who spoke them had been president for almost nine years, and he could not stand without braces and a steadying arm."]),
("H3",["This is the story of Franklin Roosevelt, and of the Sunday morning that changed his presidency."]),
("A1",["Franklin Delano Roosevelt was born on January thirtieth, eighteen eighty-two, into a wealthy family at Hyde Park, New York.",
       "In the summer of nineteen twenty-one, at thirty-nine, he was struck by polio. He never walked unaided again."]),
("A2",["He went back into politics anyway. He was elected governor of New York in nineteen twenty-eight, and in November nineteen thirty-two, in the middle of the Great Depression, he was elected president."]),
("A3",["He took the oath on March fourth, nineteen thirty-three. About one in four American workers had no job."]),
("A4",["The New Deal that followed put millions to work, regulated the banks, and created Social Security. In nineteen forty, voters gave him a third term, something no president had ever had."]),
("A5",["By then, Europe was at war. Germany had invaded Poland in nineteen thirty-nine, and France had fallen the next summer. Most Americans wanted to stay out of it."]),
("A6",["Roosevelt did not think the country could stay out of it. At the end of nineteen forty, he told the nation what he thought it should become."]),
("A7",["In March nineteen forty-one, Congress passed Lend-Lease, which let him send weapons to Britain without being paid up front."]),
("B1",["Across the Pacific, a different war had been running for years. Japan invaded China in nineteen thirty-seven."]),
("B2",["That December, Japanese aircraft sank the American gunboat U.S.S. Panay on the Yangtze River. Japan apologized and paid, and the United States let it pass."]),
("B3",["In July nineteen forty-one, Japanese forces moved into southern Indochina. Washington answered by freezing Japanese assets and cutting off oil exports."]),
("B4",["On November twenty-sixth, Secretary of State Cordell Hull gave Japan's ambassadors a proposal that required Japan to withdraw from China. Japan's leaders took it as an ultimatum."]),
("B5",["That same day, six Japanese aircraft carriers sailed from the Kuril Islands. The plan was Admiral Isoroku Yamamoto's. The commander at sea was Vice Admiral Chuichi Nagumo, aboard the carrier Akagi."]),
("B6",["A day later, Washington warned its Pacific commanders that an attack was likely. None of the warnings said where."]),
("B7",["Japan's final message, which broke off the talks, was meant to reach Washington at one o'clock on Sunday afternoon, early morning in Hawaii. It arrived after the attack began."]),
("B8",["At six thirty-seven that morning, the destroyer U.S.S. Ward sank a midget submarine outside Pearl Harbor, the first American shots of the Pacific war. An Army radar post on Oahu also saw a large group of aircraft heading for the island. Neither warning stopped what came next."]),
("C1",["The first bombs fell at about eight o'clock. Altogether, three hundred and fifty-three Japanese aircraft came in two waves from six carriers."]),
("C2",["Battleship Row, where the Pacific Fleet's battleships lay beside Ford Island, took the worst of it. A bomb ignited the forward magazine of the U.S.S. Arizona. She blew apart, and one thousand one hundred and seventy-seven men died aboard her."]),
("C3",["The Oklahoma capsized. The West Virginia and the California settled to the bottom of the harbor."]),
("C4",["Within two hours it was over. Two thousand four hundred and three Americans were dead, and one thousand one hundred and seventy-eight were wounded. The Navy counts four battleships sunk and one hundred and eighty-eight aircraft destroyed. Japan lost twenty-nine planes. The American aircraft carriers were not in the harbor."]),
("C5",["In Washington it was early afternoon. Roosevelt was finishing lunch in his study on the second floor of the White House when Navy Secretary Frank Knox called to say that Japan had attacked Pearl Harbor. His aide Harry Hopkins could not believe it. Roosevelt did."]),
("C6",["That evening he dictated a short message to his secretary, Grace Tully. His first line said, a date which will live in world history. He crossed out the words world history, and wrote infamy."]),
("C7",["At twelve thirty the next day, December eighth, he went to the Capitol, with his son James at his side in uniform, and spoke for about six minutes."]),
("C8",["Before that Monday was over, the Senate voted unanimously for war. In the House, one member, Jeannette Rankin of Montana, voted no. Roosevelt signed the declaration that afternoon."]),
("D1",["On December eleventh, Germany and Italy declared war on the United States, though their pact with Japan did not require it. Congress declared war on both the same day."]),
("D2",["In Hawaii, crews began raising and repairing the sunken ships. Most of the battleships would fight again."]),
("D3",["Admiral Husband Kimmel and General Walter Short, the commanders in Hawaii, lost their posts. Nine official inquiries over the next five years found misjudgment, too much secrecy, and poor coordination between the Army and the Navy."]),
("D4",["Some writers later claimed that Roosevelt knew the attack was coming and let it happen. Most historians reject that. The record shows that no Japanese message decoded before the attack named Pearl Harbor, and that Washington's own warnings never said where Japan would strike."]),
("D5",["The war also came home. In February nineteen forty-two, Roosevelt signed Executive Order ninety sixty-six. More than one hundred thousand people of Japanese ancestry, most of them American citizens, were removed from the West Coast and held in camps."]),
("D6",["In April, sixteen B-twenty-five bombers launched from the carrier Hornet and bombed Tokyo. In June, at Midway, American aircraft sank four Japanese carriers. All four had been in the strike force that hit Pearl Harbor."]),
("D7",["He won a fourth term in nineteen forty-four, and met Churchill and Stalin at Tehran and Yalta. By early nineteen forty-five, he looked exhausted."]),
("D8",["On April twelfth, nineteen forty-five, at Warm Springs, Georgia, he died of a cerebral hemorrhage at the age of sixty-three. Germany surrendered less than four weeks later, and Japan that summer."]),
("D9",["He never lived to see the end of the war he had asked Congress to declare, in six minutes, on a Monday afternoon in December."]),
]
if __name__=='__main__':
    n=0
    for k,ss in S:
        w=sum(len(s.split()) for s in ss); n+=w
    print('words',n,'sentences',sum(len(s) for k,s in S))
