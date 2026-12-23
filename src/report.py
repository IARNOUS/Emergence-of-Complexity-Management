from reportlab.pdfgen.canvas import Canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor
from reportlab.platypus import Paragraph
from reportlab.lib.styles import ParagraphStyle
import os
for name,file in [('L','400Regular'),('B','700Bold')]:
    pdfmetrics.registerFont(TTFont(name,os.path.join(os.environ.get('LATO_DIR','/usr/share/fonts/truetype/artifacts/lato'),'Lato_'+file+'.ttf')))
pdfmetrics.registerFontFamily('L',normal='L',bold='B')
ink='#142e45';muted='#465e71';teal='#006f6b';pale='#e8f4f2';line='#cedce3';rust='#a6411d'
c=Canvas('Gap_Study_Checked.pdf',pagesize=(612,792))
c.setTitle('The shared press | Why five and seven differ')
def txt(x,y,s,size=10,f='L',color=ink):
    c.setFillColor(HexColor(color));c.setFont(f,size);c.drawString(x,y,s)
def rule(y):
    c.setStrokeColor(HexColor(line));c.line(46,y,566,y)
def par(s,sz=11.2,lead=14.8,color=ink,after=7):
    global y
    p=Paragraph(s,ParagraphStyle('body',fontName='L',fontSize=sz,textColor=HexColor(color),leading=lead))
    h=p.wrap(520,700)[1];y-=h;p.drawOn(c,46,y);y-=after
def head(n,t,k):
    global y
    txt(46,752,'COMPLEXITY MANAGEMENT     /     SHARED PRESS',9.1,'B',teal)
    txt(466,752,k,9,'B',muted);rule(740)
    txt(46,701,t,23,'B');y=683
    rule(43);txt(46,26,'The shared press     /     Research note     /     December 2026',9,'L',muted)
    txt(529,26,str(n)+'   /   8',9,'B',muted)
def sub(s):
    global y
    y-=16;txt(46,y,s,14,'B',teal);y-=8
def end():
    print('bottom',y);assert y>47;c.showPage()
def table(rows,widths):
    global y
    for i,row in enumerate(rows):
        y-=22;c.setFillColor(HexColor(pale if not i else '#f3f6f8' if i%2 else '#ffffff'));c.rect(46,y,520,22,fill=1,stroke=0)
        x=54
        for t,w in zip(row,widths):
            txt(x,y+6.5,t,10.3,'B' if not i else 'L',teal if not i else ink);x+=w
    y-=8
def eq(s):
    global y
    y-=23
    c.setFillColor(HexColor(pale));c.rect(46,y,520,28,fill=1,stroke=0)
    txt(58,y+8,s,11.9,'B',teal);y-=10
def bar(d):
    global y
    x=[int(i in (0,1,2,3,4,10)) for i in range(13)]
    u=[x[t]+x[t-d] for t in range(13)]
    q=[0]
    for i in u*2:q.append(max(0,q[-1]+i-1))
    q=q[13:26]
    for j,(label,row) in enumerate([('Tick',range(13)),('Team launches',x),('New requests',u),('Already waiting',q)]):
        y-=19;txt(46,y+3,label,10,'B' if j==0 else 'L',muted)
        for i,v in enumerate(row):
            xx=161+i*31.3
            color=('#f2f5f8' if j==0 or not v else (rust if (v==2 or j==3) else teal))
            c.setFillColor(HexColor(color));c.rect(xx,y,30,18,fill=1,stroke=0)
            txt(xx+(9 if v>=10 else 12),y+4.4,str(v),10,'B',muted if color=='#f2f5f8' else '#ffffff')
    y-=8
head(1,'Why five and seven behave differently','01    /    FINDING')
par('Two workshops admit exactly the same sets of conflict-free launch times. In one, ordinary waiting can sustain a slower rhythm forever. In the other, every allowed start leads to full coordination with probability one.',13,18)
sub('The model and its assumptions')
par('Six teams share one press. Each product has two parts, A and B. Both workers begin at time s. They request the press at s and s + d, respectively, for one tick each. A part takes 12 ticks plus its own press wait. The next product starts when both parts finish. The oldest request goes first. Every tie is broken independently and uniformly.')
eq('Next start = s + 12 + max(wait of A, wait of B).')
par('The press never rests when a request is waiting. It has no outages. The six initial launch times are independent and uniform on ticks 0 to 11, with an empty press queue. Success means that after some finite time nobody ever waits again.')
sub('What the exact calculation adds')
table([['Measure','Gap 5','Gap 7'],['Settled by tick 2,400 in the original trials','33 / 512','491 / 512'],['Probability of settling by 2,400 ticks (numerical)','7.1368%','95.7105%'],['Eventual success from random starts','7.1368%','100%'],['Recovery after delaying one launch in operation','31.5561%','100%'],['Distinct long-run classes after ignoring names','3','1']],[320,104,96])
par('In the trials, settling means 24 consecutive ticks without waiting. Propagating the state probabilities gives the second row. At gap five, the finite and eventual probabilities agree to the precision shown. Recovery means reaching any quiet rhythm after holding one launch back by a tick while other products stay in progress.')
sub('Research assessment')
par('Prior work already studies cyclic schedules, reachability, congestion cycles and the spontaneous organization of access. The defensible candidate contribution is narrower. Reversing a request gap preserves static feasibility but can change which recurrent patterns exist. We construct a family of persistent delays and prove why this family cannot survive the reversal.')
par('<b>Scope.</b> For n ≥ 4, the reverse-gap argument excludes a specific type of congestion at the larger gap. Complete convergence at seven relies on a separate exhaustive argument for six teams. The queue rule is supplied. The evidence concerns the formation of a timetable under that rule. It does not demonstrate the origin of managers, institutions or cognition.',10.7,14.8,muted)
end()
head(2,'How a one-tick delay reproduces itself','02    /    MECHANISM')
par('Imagine a candidate 13-tick rhythm. Teams launch at ticks 0, 1, 2, 3, 4 and 10 and repeat after 13. Check whether the requests themselves force this rhythm to continue. The tables include work begun in the preceding period.',12.1,16.5)
sub('Gap five    /    A self-sustaining queue')
bar(5)
par('At tick 2, the team starting now meets the second request of the team that started at tick −3 (tick 10 of the previous period). One waits. From ticks 3 through 10 one new request arrives each tick. The older request always wins. The press clears the queue at tick 11 and sits idle at tick 12.')
par('The first five teams all encounter the backlog at their B visits, at ticks 5 through 9. The last team encounters it at A, tick 10. Every team therefore waits one tick on at least one part, regardless of who won the original tie. Each next launch is 13 ticks later. The same collision is regenerated.')
sub('Gap seven    /    The same pattern breaks')
bar(7)
par('The two bursts now occur at ticks 4 and 10. The team starting at 0 finds no backlog and no tie at either 0 or 7. Its next launch occurs at 12, one tick before the proposed rhythm requires it. This alone destroys the pattern. Page 4 rules out every robust pattern of this particular type at gap seven.')
sub('Why static scheduling misses the distinction')
par('For full operation without delay, a launch reserves two slots on a 12-tick circle. The pair {s, s + 5} can also be written as {s + 5, s + 5 + 7} modulo 12. The same edges form a 12-cycle with two perfect matchings, giving even or odd launch slots. In the slower rhythm the clock is 13. Now 5 and 7 no longer reverse each other. The queue also remembers who arrived earlier.')
par('The rows marked “Already waiting” count requests carried into the tick, before its new arrivals. Backlogs are calculated for repeated candidate launch times, then tested for consistency with the actual restart rule.',10.3,14,muted)
par('<b>Interpretation.</b> The slow pattern still produces six products in 13 ticks, or 92.31% of peak output. A large difference in the likelihood of perfect timing can therefore coexist with a modest difference in production.',10.7,14.4)
end()
head(3,'A family of delays that cannot clear','03    /    PROOF A')
par('<b>Proposition 1.</b> Let n ≥ 4 teams have nominal period P = 2n. Under oldest-first service and gap d = n − 1, consecutive initial starts 0, 1, …, n − 1 can never settle into delay-free operation. With fresh fair ties, they enter a persistent period P + 1 launch pattern with probability one.',12,16.4)
sub('Proof    /    Follow the launch times')
par('Measure times relative to the first launch of a group of n products. Keep the first launch at 0. Write R(r) for the entire set {0, r, r + 1, …, n + r − 2} together with the boundary queue shown below. We start with R(1). The next two possibilities are R(2) and R(3). For R(3) one request from the previous group is waiting at 0. For R(1) and R(2) the queue starts empty.')
table([['Relative starts','Boundary queue','If A wins the tie','If B wins the tie'],['R(1) = 0, 1, …, n − 1','Empty','R(1) after P + 1','R(2) after P'],['R(2) = 0, 2, …, n','Empty','R(2) after P + 1','R(3) after P'],['R(3) = 0, 3, …, n + 1','One old B','R(3) after P + 1','R(3) after P + 1']],[154,107,131,128])
par('The first team’s B request at n − 1 coincides with one of the other A requests for all three values of r. At R(3) the old B has already delayed A at 0, and the line cleared at tick 1. No other request is ahead of the tie. From tick n through 2n + r − 3 exactly one fresh request arrives at every tick. First come the remaining A requests, if any, then the B requests of all other teams.')
par('There are two requests at the tie and then one new request per tick. Thus no wait exceeds one tick, and each later B waits exactly one tick. Thus every team except the first shifts forward by P + 1. The first team shifts by P if it has no delay on either part. Otherwise it shifts by P + 1. In R(1) and R(2) this depends on the tie. In R(3) its A was already delayed.')
par('The last delayed B uses the press at 2n + r − 2. This is exactly the next first launch when R(2) moves to R(3), and again when R(3) repeats. It supplies the old B assumed at the boundary. All other rows start the next group with an empty queue. This verifies the table inductively.')
par('Every row contains a collision. The first two rows each have probability 1/2 of advancing at every visit. They are eventually left with probability one. R(3) repeats regardless of the tie. For n = 6 its launch set {0, 3, 4, 5, 6, 7} becomes the example on page 2 after a circular shift.',11.1,15.1)
par('<b>Static control.</b> For even n both gaps n ± 1 are coprime to 2n. Either admits perfect coordination. For odd n they partition the slots into two odd cycles. The delay construction holds there too, but perfect coordination is already impossible.',10.5,14.2,muted)
sub('For six teams')
par('The three relative launch sets are {0,1,2,3,4,5}, {0,2,3,4,5,6} and {0,3,4,5,6,7}. The last starts with one old request at the press. Keeping that request in the state is essential. Launch offsets alone do not describe the dynamics.',10.9,14.8)
end()
head(4,'Why reversing the gap breaks the loop','04    /    PROOF B')
par('<b>Proposition 2.</b> Let n ≥ 4, P = 2n and d = n + 1. No fixed launch pattern gives every team the same interlaunch time H = 2n + 1 for every way of breaking ties. Other forms of recurrent delay require separate analysis.',12,16.1)
sub('The queue on the longer clock')
par('Suppose such a schedule exists. Each team’s larger wait must be exactly one. No request can wait two ticks. Launches must be distinct. If two teams launched together, both their A and B requests would coincide. Neither tie could have an earlier request ahead of it. The same team could win both ties and relaunch too early.')
par('A fixed repeating input has 2n requests per H ticks. The queue length evolves independently of which tied request wins. With one spare tick per period, the backlog must eventually clear. From the first idle tick the queue repeats every H ticks, with one idle tick per period. Call that tick 0. Index the clock by i in the order 0, d, 2d, … modulo H. This visits every tick. Since 2d = H + 1, one step in actual time advances the new index by two. Let x(i) be the launch indicator and q(i) the backlog before new arrivals. Both are binary since two old requests would force a wait of at least two ticks. The two possible arrivals are x(i) and x(i − 1).')
eq('q(i + 2) = max{0, q(i) + x(i) + x(i − 1) − 1}.')
par('A launch at i needs q(i) = 1 or q(i + 1) = 1. Otherwise the worker on each part could win its tie. Both visits occur before the next launch, and choosing the first winner cannot affect the backlog at the second visit. The idle tick gives x(−1) = x(0) = q(0) = q(2) = 0. Only two cases remain.')
sub('Case 1    /    q(1) = 0')
par('At i = 1 both visits would see zero backlog, so x(1) = 0. The recurrence gives q(3) = 0. Induction forces every later launch to vanish. This contradicts n launches.')
sub('Case 2    /    q(1) = 1')
par('Consider the triple T(i) = (x(i − 1), q(i), q(i + 1)). We have T(0) = (0,0,1). Its predecessor must be (1,1,0), since q(1) = 1 and x(−1) = 0 require both q(−1) and x(−2) to equal 1. Conversely, a triple (1,1,0) can only be preceded by (0,0,1). Indeed, when x(i − 1) = 1 the recurrence gives q(i + 1) = q(i − 1) + x(i − 2). A zero on the left forces both terms to vanish.')
par('Tracing backwards therefore alternates two distinct triples forever. They cannot close on an odd clock of H ticks. Both cases are impossible, completing the proof.')
par('Together the propositions explain the asymmetry of the 13-tick patterns. Page 5 completes the six-team argument.',10.6,14.3,muted)
sub('Independent pattern check')
par('Exhaustively testing binary launch patterns up to rotation gives 1, 1, 2, 4, 7 and 12 robust slower patterns at the smaller gap for n = 4 through 9, respectively. The larger gap gives zero at every tested size. Pattern counts test the obstruction. They do not establish reachability from an empty queue.',10.9,14.8)
end()
head(5,'The complete six-team calculation','05    /    VERIFICATION')
par('A specific slower pattern does not by itself determine which outcome a population will reach. To settle this for six teams, we built the graph of every state reachable from the allowed starts and included every possible winner of each oldest-request tie.',12,16.4)
table([['Quantity','Gap 5','Gap 7'],['Reachable states, ignoring team names','81,087','112,755'],['Closed classes, counted by number of states','2, 19, 19','2'],['Labeled starts with no successful path','1,809,979','0'],['Labeled starts permitting success and failure','1,174,565','0'],['Labeled starts with almost sure success','1,440','2,985,984']],[308,106,106])
sub('Why this establishes the long-run behavior')
par('A state records each team’s outstanding request times relative to the present and the remaining time for any part already served. There are at most 12 outstanding requests. Under oldest-first service a waiting request can be overtaken only by peers arriving at the same tick. The clocks are bounded. Sorting teams preserves the probabilities because permuting names merely permutes tied workers. Multiple tied winners leading to one sorted successor retain their separate weights.')
par('A closed communicating class is a set of mutually reachable states with no exit. A finite Markov chain eventually enters one with probability one [13]. The two-state class launches one team every other tick. Both 19-state classes produce a 13-tick launch rhythm. They contain more states than phases because the outcome of a tie temporarily changes which part is unfinished.')
par('The two slow launch sets, up to translation, are {0,1,2,3,4,10} and {0,1,2,4,8,11}. The audit checks the launch outputs under both branches of every tie. No third congested class exists in the reachable gap-five graph. Gap seven has no closed congested class at all.')
sub('Exact probabilities, including the mixed starts')
par('Assign probability 1 to quiet classes and 0 to congested classes. At every other state set p equal to the average of successor values, counting tied workers separately. Solve in reverse component order with rational arithmetic. The average over labeled starts weights each sorted vector by 6! divided by the factorials of its launch multiplicities.')
eq('Gap 5      p = 27,538,297,220,964,206,519 / 385,862,376,302,523,187,200.')
par('The included independent verifier rebuilds states from ages, checks all probability equations and boundary values, and counts recurrent classes. Postponing a launch in an already operating perfect rhythm gives recovery probability 1888/5983 at five and 1 at seven. Returning to any quiet rhythm counts as recovery. For the 2,400-tick check, all states with 24 quiet ticks ahead were verified to remain quiet. The calculation propagates their indicator backwards for 2,376 transitions, then averages over starts.',10.6,14.4,muted)
end()
head(6,'What the literature already establishes','06    /    PRIOR ART')
par('The broad claim that a workable schedule may fail to arise has substantial precedent. The narrower comparison between complementary gaps deserves attention. Three bodies of work are particularly close.',12,16.6)
sub('1    Identical coupled tasks and cyclic production')
par('Lehoux-Lebacque, Brauner and Finke [1] study repeated identical pairs of operations separated by a prescribed delay. Khatami, Salehipour and Cheng [2] review formulations and optimization methods. With unit operations, our no-wait schedules correspond to a start separation of d or an end-to-start lag of d − 1. The slot pairing and the elementary cycle matching calculation should be treated as background.')
par('The distinction appears during congestion. Our constraint fixes the second <b>request</b>, even if the first is delayed. The two service times can end up closer together or further apart. The larger wait then moves both requests in the next product. Replacing the rule with exact separation between actual services would change the system.')
sub('2    Reachability in production and assembly systems')
par('Chauvet, Herrmann and Proth [3] study the design of cyclic production schedules. Bocewicz and colleagues [4] explicitly ask whether transitions between cyclic steady states are possible. Their work precludes claiming that the distinction between existence and reachability is itself new. The question here concerns the basins reached under one fixed, local discipline with independent random ties.')
par('Ayhan and Wortman [5] represent closed assembly systems using stochastic timing equations. Özkan and Ward [6] analyze fork–join synchronization with a shared resource. Those are close structural relatives of the maximum in the restart rule. Their throughput and heavy-traffic questions are different from classifying exact long-run rhythms at fixed finite load.')
sub('3    Contour networks and traffic dynamics')
par('Buslaev and Tatashev [7] distinguish complete and partial self-organization and describe recurring regimes with different velocities. Yashina, Tatashev and Fomina [8] compare priority rules at shared nodes. Myshkis, Tatashev and Yashina [9] investigate limit cycles and velocities on closed contour chains. D’Souza [10] studies coexisting traffic regimes and sensitivity to lattice geometry.')
par('These are the strongest conceptual precedents. A moving cluster typically carries a delay into its subsequent motion. In our model two requests proceed on separate clocks until both finish. Their waits combine through a maximum. Any claimed equivalence would need to preserve that restart map and the tie probabilities.',10.7,14.5,muted)
end()
head(7,'How much novelty remains?','07    /    ASSESSMENT')
sub('Other related mechanisms')
par('DESYNC [11] constructs an interleaved schedule by adjusting transmission phases. Barceló and colleagues [12] analyze convergence to collision-free communication with absorbing Markov chains. Corté and colleagues [14] show how collisions can drive a periodically forced system into a state without further collisions. Thus spontaneous timing order, collision avoidance, and absorption probabilities each have established literatures.')
par('The relevant difference is the update after a failed simultaneous request. Here a worker simply waits. A later delay does not add to an earlier one on the other branch. A tie may change who waits without changing any next launch. That makes a stochastic sequence of service decisions compatible with a persistent, deterministic pattern of launches.')
sub('Which claims have support?')
table([['Candidate claim','Assessment'],['Feasibility and reachability differ','Established distinction [4, 7]'],['Priority rules can change collective motion','Established phenomenon [8]'],['Finite-state absorption and class analysis','Established method [13]'],['A family of robust delays for d = n − 1','Candidate contribution, page 3'],['An obstruction for d = n + 1','Candidate contribution, page 4'],['Full six-team classes and exact probabilities','Model-specific verified result, page 5']],[293,227])
par('<b>Recommended question.</b> When does reversing a request gap preserve every feasible no-wait launch set yet change the long-run behavior of a shared production process? The hand proofs isolate a particular slowdown. The exhaustive six-team calculation covers every recurrent state accessible from the specified starts.')
sub('The remaining risk')
par('The numerical pair was selected after exploring gaps. A 12-tick clock with identical durations is resonant by design. The equal-feasibility comparison extends to every even n ≥ 4, but the proof for the reverse direction only excludes the robust one-tick slowdown. A longer or asymmetric trap at a larger n remains possible. A general convergence theorem or a counterexample is the most valuable next mathematical target.')
par('Search scope: targeted scholarly web and arXiv full-text searches, with title, abstract, primary-text and reference checks where accessible. Terms combined cyclic coupled tasks, exact lags, closed assembly networks, fork–join feedback, FIFO periodic orbits, steady-state reachability, contour networks, partial self-organization, desynchronization and absorbing chains. This is a targeted critical review. Some records were available only as abstracts. A differently named equivalent model could exist. No exhaustive priority claim is warranted.',10.4,14.2,muted)
end()
head(8,'Annotated reading list','08    /    SOURCES')
par('Each numbered title links to the source. The first group covers the model, the second covers related dynamics, and the last covers the probability calculation and its interpretation.',10.7,14.5,muted)
def ref(n,who,title,url,remark):
    par(f'<b>[{n}] {who}.</b> <a href="{url}" color="{teal}">{title}</a>. {remark}',10.5,13.4,after=7)
ref(1,'Lehoux-Lebacque, Brauner &amp; Finke (2009)','Identical coupled task scheduling: polynomial complexity of the cyclic case','https://cahiersleibniz.g-scop.grenoble-inp.fr/wp-content/uploads/2019/05/Cahier179.pdf','Cahier 179. Exact spacing and cyclic optimization.')
ref(2,'Khatami, Salehipour &amp; Cheng (2020)','Coupled task scheduling with exact delays: Literature review and models','https://doi.org/10.1016/j.ejor.2019.08.045','Survey of the optimization problem and variants.')
ref(3,'Chauvet, Herrmann &amp; Proth (2003)','Optimization of cyclic production systems: A heuristic approach','https://doi.org/10.1109/TRA.2002.807529','Design of cyclic production schedules.')
ref(4,'Bocewicz, Nielsen, Banaszak &amp; Majdzik (2018)','A cyclic scheduling approach to maintaining production flow robustness','https://doi.org/10.1177/1687814017746245','Reachability of cyclic steady states.')
ref(5,'Ayhan &amp; Wortman (1999)','An approximation for computing the throughput of closed assembly-type queueing networks','https://doi.org/10.1016/S0377-2217(97)00390-1','Timing equations and production feedback.')
ref(6,'Özkan &amp; Ward (2015 preprint)','On the Control of Fork-Join Networks','https://arxiv.org/abs/1505.04470','Shared resources, delayed synchronization and heavy-traffic scheduling.')
ref(7,'Buslaev &amp; Tatashev (2018)','Spectra of Local Cluster Flows on Open Chain of Contours','https://doi.org/10.29020/nybg.ejpam.v11i3.3292','Free movement, recurring states and partial self-organization in related networks.')
ref(8,'Yashina, Tatashev &amp; Fomina (2020)','Optimization of Velocity Mode in Buslaev Two-Contour Networks via Competition Resolution Rules','https://doi.org/10.3991/ijim.v14i10.14641','Effects of competing priority disciplines.')
ref(9,'Myshkis, Tatashev &amp; Yashina (2021 preprint)','Spectrum for Discrete Closed Chain of Contours with Cluster Movement','https://arxiv.org/abs/2112.13343','Delays and long-run velocities on a discrete chain.')
ref(10,'D’Souza (2005)','Coexisting phases and lattice dependence of a cellular automaton model for traffic flow','https://doi.org/10.1103/PhysRevE.71.066112','Dependence of recurrent motion on geometry.')
ref(11,'Degesys, Rose, Patel &amp; Nagpal (2007)','DESYNC: Self-organizing desynchronization and TDMA on wireless sensor networks','https://doi.org/10.1145/1236360.1236363','Adjustment of phases for collision avoidance.')
ref(12,'Barceló et al. (2010 preprint)','Towards a Collision-Free WLAN: Dynamic Parameter Adjustment in CSMA/E2CA','https://arxiv.org/abs/1011.4654','An absorbing-chain treatment of a protocol’s transient period.')
ref(13,'Katoen (2013)','Model Checking Meets Probability: A Gentle Introduction','https://doi.org/10.3233/978-1-61499-207-3-177','Reachability equations and closed strongly connected components.')
ref(14,'Corté, Chaikin, Gollub &amp; Pine (2008)','Random organization in periodically driven systems','https://doi.org/10.1038/nphys891','Collision-driven organization and quiescent states.')
end()
c.save()
