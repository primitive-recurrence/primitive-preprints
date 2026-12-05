# A Quadrillion Things I Love About You

Joshua Lee Pritchard · Primitive

**Public reading selection from the first private edition, v1.0, 4 December 2026.** Original cover, standalone dedication (page 2) and closing personal letter (page 16) are withheld; the remaining mathematical and literary text is transcribed from pages 3–15 and 17–18. Page figures and typeset table layouts are not preserved. Personal voice within those chapters is retained. The original edition is unchanged. References to its original companion replay are historical; that original replay has not been recovered for this publication. The separate [Missing Bit replay](../research/missing-bit/README.md) is executable and does not certify the Millennium problems.

Status note: [Clay's live register](https://www.claymath.org/millennium-problems/) and [4 December 2026 announcement](https://www.claymath.org/news/millennium-prize-problems-update/) were checked on 6 December. Statements about other researchers' proof verification are attributed, not independent claims by Primitive.

## A note to the reader
This is an annotated mathematical love letter. It places all seven Millennium Prize Problems in
one manuscript, using a personal vocabulary of reversible moves, relational signs, shadows,
witnesses and clocks. It explains their distinct mathematical questions and supplies elementary
examples that can be checked by hand or replayed in Python. It claims no new solution to a
Millennium Problem, no reduction of all seven to a single problem, and no experimental
discovery in physics.
The kinds of sentence matter. A definition fixes an object or convention. A proof establishes a
claim from stated assumptions. A computation records what a particular executable calculation
actually did. An image or proposal helps us think and still needs an argument before it can
become mathematics. Their proximity on the page does not make them interchangeable.
The mathematical status notes are dated. On 4 December 2026, Clay's register labels four
problems Unsolved, Riemann and Navier-Stokes Active, and Poincaré Solved. Clay's same-day
update discusses the announced formally verified Riemann proof and the Navier-Stokes
resolution claims. The Lean FRO and Mathlib Initiative separately certify the released Riemann
statement and proof. This edition reports those sources; it does not independently replay their
proofs. [1-3]
A future reader may know more. Please correct the status notes when you do. The questions can
remain part of this book after their answers arrive.

---

## Part I. Before the question

### 1. Why a quadrillion?
A quadrillion, in the convention used here, is 10¹⁵: one followed by fifteen zeros.
The particular integer 1,000,000,000,000,000 needs 50 binary digits or 32 ternary digits. The
accompanying script converts it both ways and returns exactly to the same integer. The base
changes; the value stays put.
That little calculation gives the title a useful edge. We can name an enormous count in a small
space. Describing the particular things being counted asks something more of us. Their
differences have to live somewhere: in the data, in a rule that actually generates them, in shared
context, or in the mind of the person reading.
If I write “a quadrillion things I love about you,” the number does not do my noticing for me. I
still have to pay attention. I still have to choose what to say, and mean it.
So let the number give the book room. Let the pages contain things small enough to hold: a
careful distinction, an honest correction, a joke that survives explanation, a sentence with your
name in it.
The first of those things is this: I want to make something you can read in your own time,
without needing to follow every leap in mine.

### 2. A little language for looking twice
In 42 Rules: A Very Good Boy, Bob lives in the story's Ohio, Pop teaches, PURR is a cat, and
Dog remains very good at being Dog. The first rule says to avoid unnecessary moves. Before
long, the story asks how one can always know which moves are unnecessary before knowing
where the puzzle ends. That question belongs here. [4]
The following words have limited jobs in this manuscript. Their definitions travel beside them,
so nobody has to inherit a private code before being allowed to read.

Word                           Its job on these pages

TADA / DATA                    A reveal and the representation that lets someone inspect it. Swapping
                               the first and third letters of TADA produces DATA.

CAT                            A reversible move with an explicitly stated rule. In one example it is the
                               integer matrix with rows (2, 1) and (1, 1).

MAT / SAT                      The place a construction starts, and a question about satisfying
                               conditions. The letter puzzle and Boolean satisfiability have separate
                               definitions.

GHOST                          Information an observation has omitted: perhaps a sign, an orientation,
                               or a count of earlier turns.

---

Word                           Its job on these pages

PURR                           Undo a sequence by applying the inverse moves in reverse order.

POP                            Inspect the particular piece or witness being asked for, with its checking
                               rule visible.

CLOCK                          A state that moves through a cycle. A complete record may also need the
                               number of completed turns.


EEL becomes LEE when its letters are reversed. POOL becomes LOOP. The letters have gone
somewhere definite; they have not vanished. These are useful little demonstrations of how a
changed view can preserve an object while changing how we read it.
There is a discipline inside the silliness. If CAT means a matrix, give the matrix. If SAT means a
Boolean decision problem, give the clauses. If GHOST means missing information, exhibit two
possibilities the observation cannot distinguish. If a word changes its mathematical job, say so.
That is how I want this language to welcome you, Polina. You can ask what a word means. You
can ask me to slow down. You can turn the page back. The explanation owes you a way in.

### 3. A return keeps its history
For every integer n there are unique integers q and r such that
n = 4q + r, with 0 ≤ r < 4.
Think of r as the hand of a four-position clock. Think of q as the ledger of complete turns. At n =
0 the pair is (0, 0). At n = 4 it is (1, 0). The hand occupies the same position; the complete
records differ.
The same rule works backwards. At n = -1 the pair is (-1, 3). A signed history fits the same
arithmetic, provided we keep the convention for the remainder.
Four ordinary zeros still add to zero. Four counted advances can bring a hand to zero while
increasing its turn count. The additional information is in the counting rule and the ledger. We
can point to it.
A return is not an erasure.
If you open this book twice, the printed pages may be the same. You will have brought another
interval of your life to them. I cannot store that interval in the clock face. I can leave a date and a
margin beside it.
The prequel ends here, with a modest request: keep enough of the history to understand the
return.

---

## Part II. While we are here

### 4. P versus NP: the toy and its instructions
The mathematical question. Does every decision problem whose yes-instances have certificates
of polynomially bounded length, checkable in deterministic polynomial time, also have a
deterministic polynomial-time decision algorithm? The size is the length of the encoded input,
and the guarantee must cover every input. This is the question P = NP. [5]
In our language, SAT asks whether the toy can be arranged to meet all its instructions. A
satisfying assignment is a witness: an arrangement whose individual conditions can be checked.
POP may mean opening that witness and checking it. TADA is what we say when an
arrangement appears. DATA is what allows somebody else to inspect how it works.
There is a real, small letter puzzle in the notebook. Number the alphabet from A = 0 to Z = 25
and do arithmetic modulo 26, separately in each letter position. Then
2CAT - MAT = SAT.
In the first position, 2 × 2 - 12 = -8, and -8 is 18 modulo 26: S. A and T remain where they were.
We have proved a fact about that alphabet operation. The ordinary word SAT and the
computational problem SAT meet in a joke; the proof obligations of the computational problem
remain their own.
Another small puzzle has more useful mathematical structure. Put a plus or minus at each corner
of a triangle. Label each edge plus when its endpoints agree, minus when they disagree. If the
corner signs are a, b, c, the edges are ab, bc, ca, and their product is always one. The eight corner
assignments yield only four edge patterns. [4, 6]
Knowing one corner restores the orientation of the others. Related copy-and-flip constraints can
be propagated through a graph. Arbitrary Boolean formulas can impose different interactions, so
success on this restricted family needs its family name attached.
A serious solver claim must also count the work of constructing its representation, finding its
next move and reading its answer. Calling a step “lazy” can name a good strategy; it does not
remove that step from the account. Worst-case guarantees require a bound that survives
increasing input length. [5]
Polina, I want the book to be considerate in the way a good witness is considerate. When it says
that something works, it leaves you the conditions. You should be able to find out what I meant
without guessing what I quietly assumed.

### 5. Riemann: the line in the mirror
The mathematical statement. Every nontrivial zero of the meromorphic continuation of the
Riemann zeta function has real part 1/2. The familiar series ζ(s) = Σ n⁻ˢ starts in the region Re(s)
> 1; continuation is needed before discussing the critical strip. The statement concerns all
nontrivial zeros, and its significance reaches into the distribution of primes. [7]

---

A flip is a natural invitation into this problem. A pattern has a partner. A reflection has an axis.
Our clocks and folded pictures teach us to look for those relationships.
They also teach us to ask what the relationship actually forces.
Consider the four complex points 1/3 + 7i, 2/3 + 7i, 1/3 - 7i, and 2/3 - 7i. The collection respects
reflection about the vertical line Re(s) = 1/2 and reflection about the real axis. None of its points
is on that vertical line. These are deliberately chosen points, not claimed zeta zeros. They show
exactly why mirror symmetry, by itself, cannot establish the Riemann statement.
GHOST has a useful job here: remind us to retain the distinction between having a partner and
occupying the centre. If a diagram suppresses that difference, the diagram has suppressed part of
the question.
This chapter is being written while the historical record is changing. The Lean FRO and Mathlib
Initiative report that Alpöge's released proof establishes the correct Riemann statement and
passes their verification checks. Clay's 4 December 2026 update acknowledges the
announcement and describes the continuing work toward rigorous human understanding. Those
achievements belong to their authors and verifiers. Our mirror example supplies no part of their
proof. [2, 3]
I like the obligation to explain after an answer has arrived. A checked conclusion can be a
beginning for understanding. There is still work in finding the language that lets another person
enter the argument.
You should not have to stand outside a page because I enjoyed the moment of discovery more
than I attended to the explanation. I want both moments in this book: the surprise, and the patient
account of what happened.

### 6. Hodge: what the shadow remembers
The mathematical question. Let X be a smooth complex projective variety. Is every rational
cohomology class of type (p, p) in degree 2p a rational linear combination of classes of
codimension-p algebraic cycles? Those hypotheses are part of the question: smooth, complex,
projective, rational, and of the specified type. [8]
An algebraic variety is built from polynomial equations. Cohomology is one way of recording
aspects of its global shape. Algebraic cycles provide particular geometric pieces and associated
cohomology classes. Hodge asks whether all the specified classes can be accounted for by
rational combinations of those algebraic pieces. [8]
The word “shadow” gives us a route into that relationship, provided we remember that the
mathematical objects have precise names. A Hodge class is not an ordinary silhouette. The
conjecture is a particular bridge between algebraic geometry and cohomology.
Our triangle gives a smaller lesson about indirect descriptions. The edge signs record relations
among three corners. Flipping every corner leaves all three edges unchanged:
(a, b, c) and (-a, -b, -c) have the same edge record.

---

The edges tell us something true. They also leave something undecided. One additional corner
sign resolves that particular ambiguity. The four-triangle note goes on to a distinct linear
construction: four suitably normalised vectors reconstruct a vector in three dimensions through
an exact tight-frame identity. These two operations share a useful picture, while their domains
and formulas differ. [6]
It is tempting to let the phrase “another view” do unlimited work. A useful complementary
observation must actually distinguish the alternatives that matter. Sometimes it does. Sometimes
it repeats what we already knew. The small theorem in Part III states that distinction without
needing a picture.
For Hodge, the task is much more specific than adding a camera or a bit. A proposed algebraic
representative must have the required class. The elementary reconstruction example leaves that
obligation untouched.
Polina, I hope I keep remembering that a description of you is also an observation with limits. A
page can say something sincerely and still leave an entire person beyond it. I want the book to
make room for your own account, including the parts I did not know to ask about.

### 7. Yang-Mills and the mass gap: the quiet and the first note
The mathematical task. For every compact simple gauge group G, construct a nontrivial
quantum Yang-Mills theory on four-dimensional Euclidean space satisfying the required
axiomatic properties, and establish a strictly positive mass gap. In the associated Hamiltonian
picture, after vacuum energy is set to zero, there is an interval (0, Δ), with Δ > 0, containing no
spectrum. The construction and the gap both matter. [9]
Here our language approaches a difficult boundary between a symbol and a physical theory. A
register may display zero. A quantum vacuum has a mathematical meaning within its theory. A
stored carry has an arithmetic meaning within its encoding. Each must be understood through the
rules that define it.
“The quiet and the first note” is an invitation to imagine a lowest permitted positive excitation
scale. It does not identify a field-theoretic mass gap with the sound of a room or the spacing of
an ordinary clock.
There is another useful invitation in GHOST. Several descriptions may represent the same
physical configuration, so we must distinguish a change of description from a change in a
physical observable. In quantum field theory, the word “ghost” also has established technical
uses. Our story character does not automatically become one of those mathematical fields.
Suppose a finite matrix has two eigenvalues, zero and one. Its positive gap is immediate. A
sequence of matrices could instead have eigenvalues zero and 1/N. Every finite member has a
positive gap, while those gaps tend to zero. This elementary example explains why a finite
computation needs a uniform bound before it can support a claim about a limiting gap.

---

A lattice simulation must address a far richer set of issues to reach the continuum quantum
theory. A small SU(2) identity or a successful reversible traversal gives a defined piece of
mathematics; the full construction still requires its own proof. [9]
I want to keep that care when I write something large for you. The scale of a promise should be
visible. The words “always” and “everything” ask a great deal of the person using them. I can
begin with a page, check it, and make another. A gift can grow through that kind of attention.

### 8. Navier-Stokes: the cup and the current
The original mathematical challenge. For incompressible flow in three spatial dimensions with
positive viscosity, establish global smooth solutions for every admissible smooth divergence-free
initial velocity with zero external force, or give an admissible breakdown example. Fefferman's
official alternatives distinguish the whole-space and periodic settings. The breakdown
alternatives permit suitably controlled smooth forcing; the hypotheses must be preserved when
describing a claimed resolution. [10]
With the density convention absorbed into pressure, the equations can be written
∂ₜu + (u · ∇)u = -∇p + νΔu + f, with ∇ · u = 0 and ν > 0.
Velocity u changes in time. Pressure p enforces incompressibility. Viscosity ν contributes
dissipation. The external force f contributes work. A clock tells us when to ask for the next state;
it does not guarantee that an approximation describes that state correctly.
For a sufficiently smooth solution with periodic boundaries, or sufficient decay at infinity,
multiply the velocity equation by u and integrate. Incompressibility and the boundary conditions
remove the integrated transport and pressure terms. Integration by parts converts the viscosity
term into a negative squared-gradient integral. We obtain
d/dt [(1/2)∫|u|² dx] = -ν∫|∇u|² dx + ∫f · u dx.
This is the kind of dyno I want in the notebook: change in kinetic energy, viscous loss, and input
work in one account. The equality assumes the regularity and boundary conditions used in the
calculation. It does not by itself control every derivative needed for global smoothness in three
dimensions. [10]
The eel can trace a lively path across the page. Calling that path chaotic does not prove a
singularity. A numerical failure may come from the method. A smooth numerical run covers
only the specified calculation. Refinement, independent checks and a stated forcing model help
us learn what a run supports.
Clay currently calls this problem Active and has acknowledged claims of a resolution. This
chapter explains the original challenge and an elementary energy calculation; it does not
independently assess the announced proof or claim that every neighbouring fluid question has
been settled. [1, 2, 11]
There is a practical affection in keeping the whole account. I want a future reader to see what
entered a calculation, what left it, and what was left uncertain. If a run disagrees with what I

---

hoped, it deserves a place in the record too. The notebook should help another person understand
the work, even when its author wanted a different answer.

### 9. Birch and Swinnerton-Dyer: two accounts of the same curve
The mathematical statement. For an elliptic curve E over the rational numbers, the order of
vanishing of its L-function at s = 1 equals the rank of its group of rational points:
ordₛ₌₁ L(E, s) = rank E(Q).
The group of rational points is finitely generated: a finite torsion part together with r independent
infinite-order directions. The rank r counts those independent directions. A refined version of the
conjecture also identifies the leading coefficient using arithmetic invariants. [12]
Here DATA and TADA can name two ways of reading the same object. One account concerns
rational points and the group they form. Another concerns an analytic function assembled from
arithmetic information, including point counts modulo primes. The conjecture identifies a precise
quantity in one account with a precise quantity in the other. [12]
The distinction between rank and the number of points matters. One independent infinite-order
point already supplies infinitely many integer multiples. Two independent directions also supply
infinitely many points, but the rank has changed. Saying “there are infinitely many” has
forgotten something the conjecture asks us to retain.
Our clock offers a modest analogy. Seeing its hand at zero can mean no completed turn or many
completed turns. A count that collapses those histories can be correct as far as it goes and
insufficient for the next question.
A finite search for rational points has a similar need for explicit scope. It records the points
searched and found. To establish that no further independent point exists, it needs a completeness
argument. Looking a long way is a fact about the search; exhausting the mathematical possibility
is a further claim.
The attraction of two accounts is the possibility that one makes a difficult feature of the other
visible. The work lies in proving the correspondence with all its conditions attached. Naming the
two views DATA and TADA does not provide that proof, but it gives us a memorable place to
ask for it.
Polina, you can read this book through its equations or through its dedication. I have tried to
make both readings worth the time. They are accounts of one intention: to make something
careful enough to keep and personal enough that you know who it was made for.

### 10. Poincaré: a door that opened
The theorem. Every closed, simply connected three-dimensional manifold is homeomorphic to
the three-sphere S³. Closed means compact without boundary. Simple connectivity includes path
connectivity and the possibility of contracting every loop to a point. Perelman established the
result through work on Ricci flow and geometrization; Clay lists it as Solved. [13]

---

The three-sphere is a three-dimensional space. It is different from the familiar two-dimensional
surface of a ball, and from the solid three-ball. One way to define it is the set of points (x₁, x₂, x₃,
x₄) in four-dimensional Euclidean space satisfying
x₁² + x₂² + x₃² + x₄² = 1.
Our word LOOP belongs naturally here, but its quantifier matters. We are asking about every
loop in the manifold. PURR undoing one chosen traversal shows that the chosen sequence was
reversible. That alone does not show that every loop contracts, or establish the shape of the
surrounding space.
A projected tangle can also hide essential information. Lines that cross on paper need not meet in
the object being depicted. An overpass needs its over-and-under record. A silhouette that loses
that record may have lost the feature we wished to investigate.
These are habits of attention, useful before we approach the theorem. Perelman's proof requires
much more. Its completed status gives this chapter a different ending: the door really did open,
and somebody's sustained mathematical work opened it. [13]
I wanted this theorem in the same book as the difficult questions because I want the future to
remain allowed to surprise us. A question may survive a long time and then acquire an answer.
An answer may demand a long explanation. The work of understanding can continue through
both changes.
If our grandchildren read a later edition, they may find this chapter familiar and another chapter
transformed. Let them update the dates. Let them add a reference. Let them say that the world
knew something by then that we were still learning how to describe.
The page will have done something good if it gives them somewhere to begin.

---

## Part III. For whoever opens this next

### 11. What can fit in one paper?
Seven problems can share a manuscript without sharing a proof. Each has its own objects,
hypotheses and desired conclusion. The common discipline here is to ask what our representation
preserves, what our evidence establishes, and what further argument the conclusion requires.
There is a small general proposition that makes one part of this discipline exact. It is an
elementary factorization principle, included with its proof rather than offered as a new discovery.
Proposition: when an observation is enough. Let X be a set of possible states, let Φ: X → Y be
an observation, and let f: X → Z be the answer we want. There is a decoder g defined on Φ(X)
such that f = g ∘ Φ if and only if f has the same value on every pair of states that Φ maps to the
same observation.
Proof. If f = g ∘ Φ and Φ(x) = Φ(x′), then f(x) = g(Φ(x)) = g(Φ(x′)) = f(x′). Conversely, suppose
f is constant on each such collection of states. For an observed value y in Φ(X), define g(y) to be
the common value of f on the states with observation y. The constancy assumption makes that
definition unambiguous, and g(Φ(x)) = f(x). This proves both directions.
In our language: if the same shadow can conceal different answers, that shadow alone cannot tell
us which answer is right. A complementary observation is sufficient exactly when the combined
observations no longer merge states with different required answers.
That theorem says nothing by itself about how quickly a decoder can be found or evaluated. It
does not guarantee a computable decoder in an arbitrary infinite setting. Existence, efficient
construction, numerical stability and physical measurability are different obligations.
The seven chapters bring different obligations into view. P versus NP explicitly asks for a
resource bound. Riemann concerns every nontrivial zero. Hodge asks for particular algebraic
representatives. Yang-Mills needs a continuum quantum construction and a positive gap. Navier-
Stokes requires the specified evolution and its regularity or admissible breakdown. Birch and
Swinnerton-Dyer links two exact invariants. Poincaré characterizes a manifold under precise
global conditions.
The shared language can help us notice where a proposed argument owes more work. It has
earned its place if it makes that missing step easier to state.

### 12. The small things we actually checked
The accompanying Python script uses exact integer arithmetic and the standard library. It is a
replay of the elementary illustrations in this edition. The domains were specified in the script; no
parameters were fitted to a target. There is no performance comparison, random sampling,
physics simulation or Millennium proof verification hidden behind the word “checked.”

---

Illustration              Executed result                           What the result supports

Letter arithmetic         2CAT - MAT gives SAT modulo 26;           The defined letter operations.
                          TADA becomes DATA under the
                          stated swap; EEL reverses to LEE.

Relational triangle       All 8 corner assignments give 4 edge      The exact ambiguity and its
                          patterns, with 2 preimages per            resolution in this example.
                          pattern. Adding one corner sign
                          reconstructs all 8.

One shadow or two         Of all 16 Boolean functions on four       A finite illustration of the
                          states, 4 are recoverable from Φ = (0,    proposition, retaining the 12 failures
                          0, 1, 1). All 16 are recoverable after    for the single observation.
                          adding Ψ = (0, 1, 0, 1).

Four-position clock       All 8,193 integers from -4,096 to         A finite check of the general division
                          4,096 reconstruct from their quotient     identity.
                          and remainder, with 0 failures.

CAT and PURR              The matrix with rows (2, 1), (1, 1)       Exact reversibility of this specified
                          and its inverse with rows (1, -1), (-1,   map.
                          2) return all 6,561 tested integer
                          vectors, with 0 failures. Their two
                          matrix products are the identity.

A quadrillion in two      50 binary digits, 32 ternary digits,      Radix conversion of this particular
bases                     exact return to 10¹⁵.                     integer.


The CAT test uses both coordinates from -40 through 40. The matrix identity supplies the
general proof of reversibility; the finite run illustrates it. If a sequence contains several different
reversible moves, PURR must reverse their order as well as invert each move.
The ternary representation of the title's integer is 11212010201001210101011021212001. An
arbitrary block of 32 trits has 3³² possible states and needs 51 bits for a fixed-width binary
encoding. This does not conflict with the particular integer needing only 50 bits. A representation
of one known value and a code accommodating every value in a range answer different
questions.
The receipt retains the triangle rows and all sixteen shadow-function results, including the
failures. That is a small way of practising the record-keeping the rest of the book asks for.

---

### 13. A ledger for the next edition
Kind of claim            What this edition contains               What would justify saying more

Elementary               Explicit letter operations, division     A new statement with its definitions
mathematics              with remainder, triangle identities,     and a valid proof.
                         matrix inverses, and the observation
                         proposition.

Executed examples        The finite exact checks and raw          A specified new test, actual
                         receipt listed above.                    execution, and the results including
                                                                  failures.

Millennium               Attributed statements, dated status      A proof of the required statement,
mathematics              notes and explanatory connections.       with its full hypotheses and
                                                                  independent scrutiny.

Common language          A way of comparing what seven            Explicit maps and proofs before
                         distinct problems ask us to establish.   claiming an equivalence or a
                                                                  reduction.

Physical evidence        None supplied by this manuscript.        Independently calibrated observations
                                                                  and a tested model with a complete
                                                                  account of uncertainty.

The dedication           A personal gift, written in the first    The next pages we choose to add.
                         person for Polina.


This ledger also leaves room for a useful no. Twelve of the sixteen functions in the one-shadow
example cannot be decoded from that observation. Keeping those twelve is part of knowing why
the other four work.
For any future numerical experiment, write down the model, the input, the observable and the
comparison before looking at the desired result. Keep the control. Keep the run that fails. If a
proposed compression needs a shared dictionary, count it. If a physical model receives work
from a source, count it. If an argument takes a limit, say what survives the limit and why.
Those are concrete ways to make a notebook hospitable to a person who was not there when the
idea arrived.

### 14. To whoever finds the eel in the index
If you are one of the grandchildren I hoped might read this, hello.
You are allowed to laugh at the names. I put them here. You are also allowed to ask whether the
calculation is right. That is why the definitions and the little replay are here too.
You may know a different version of the mathematical world. A problem described as difficult
on these pages may be a standard theorem in your classroom. A result we welcomed may have

---

needed a correction. Somebody may have found a better way of explaining the whole subject.
Please write it down, with a date.
Keep the old page with the new one if you can. It is useful to see how an answer changed. It is
also useful to see that a person could be enthusiastic, mistaken about something, and willing to
learn.
You do not have to become a mathematician to belong in this book. You can come for the
stories. You can ask why the cat has an inverse. You can read the first page and the last page and
discover what the intervening equations were doing here.
They were part of the way I wanted to make a gift for Polina. I wanted to say something with the
tools that made me curious, and then make those tools understandable enough to share.
If you inherit the questions, make them your own. If you inherit only the habit of looking twice, I
would be glad to have left you that. If you decide a completely different question deserves your
time, there is a blank page waiting.
Try something. Write down what you tried. Give another person enough information to check it.
When you can undo a move, learn what the return keeps. When you cannot, be careful with the
next one.
And please allow Dog the unnecessary wag.

---

## Notes for keeping the book

Mathematical status on 4 December 2026
These are the labels on Clay's live register on the date of this edition. They are recorded
alongside the relevant announcements rather than treated as interchangeable with every stage of
mathematical verification, understanding or prize assessment. [1-3, 11]

Problem                         CMI register        Note for this edition

P versus NP                     Unsolved            The general deterministic polynomial-time
                                                    decision question.

Riemann Hypothesis              Active              Lean FRO and Mathlib certify the released
                                                    proof; Clay's 4 December update acknowledges
                                                    the announcement and continuing work toward
                                                    human understanding.

Hodge Conjecture                Unsolved            Rational algebraic-cycle representability with
                                                    the stated hypotheses.

Yang-Mills and the mass gap     Unsolved            The full continuum existence and positive-gap
                                                    task.

Navier-Stokes                   Active              Announced resolution claims acknowledged by
                                                    Clay; assessment and understanding continue.

Birch and Swinnerton-Dyer       Unsolved            The full conjecture, with its precise arithmetic
                                                    and analytic content.

Poincaré Conjecture             Solved              Perelman's established solution.



Sources and provenance
The original voice, vocabulary and intention belong to Joshua Lee Pritchard's supplied
conversation and notebooks. This first draft was prepared with AI assistance in drafting,
mathematical source checking, formatting and execution of the explicitly listed finite examples.
Its personal passages are proposed words for Josh's gift; they do not assert undocumented shared
experiences or statements by Polina. The only notebook files directly recovered and read for this
edition were the two named below. No claim is made to have replayed the earlier hidden-
geometry or encryption archives in preparing this manuscript.
The official descriptions below specify the original problems. Current status comes from the
separately dated sources. All web sources were consulted on 4 December 2026.
[1] Clay Mathematics Institute. The Millennium Prize Problems: live register.
[2] Clay Mathematics Institute. Millennium Prize Problems Update, 4 December 2026.

---

[3] Lean FRO and Mathlib Initiative. Lean verification of the Riemann Hypothesis, 21
November 2026.
[4] Joshua Lee Pritchard. 42 Rules: A Very Good Boy. Private notebook, recovered edition dated
2 December 2026. File: 42-Rules-A-Very-Good-Boy.md.
[5] Stephen Cook. The P Versus NP Problem, official CMI problem description, especially
section 1.
[6] Joshua Lee Pritchard. Four Triangles, Three Dimensions. Private mathematical note,
recovered edition dated 2 December 2026. File: Four-Triangles-Three-Dimensions.md. The note
identifies its signed-graph and tight-frame background and makes no priority claim for those
standard results.
[7] Enrico Bombieri. The Riemann Hypothesis, official CMI problem description.
[8] Pierre Deligne. The Hodge Conjecture, official CMI problem description.
[9] Arthur Jaffe and Edward Witten. Quantum Yang-Mills Theory, official CMI problem
description, especially the formal existence and mass-gap task.
[10] Charles L. Fefferman. Existence and Smoothness of the Navier-Stokes Equation, official
CMI problem description, alternatives A-D and the energy discussion.
[11] Clay Mathematics Institute. Navier-Stokes Announcement, September 2026.
[12] Andrew Wiles. The Birch and Swinnerton-Dyer Conjecture, official CMI problem
description.
[13] Clay Mathematics Institute. Poincaré Conjecture, official overview and account of
Perelman's solution.

Replay and revision
Run python3 replay.py --output receipt.json with Python 3. The script requires no third-party Python
package. Its receipt contains the exact finite domains, all triangle rows, all sixteen Boolean
functions in the shadow example, the matrix checks and the radix conversion. The mathematical
proofs in the text and the computation receipt have different roles.
The replay bundle contains this editable manuscript, the script, its actual receipt, the document
builder, a source record and the version checkpoint. The companion Word document and PDF
represent the same version 1.0 text. A later revision should receive a new version and keep a
concise account of what changed.
This edition's next step is an ordinary, welcome one: read it together, put a date in a margin, and
choose what the next page should say.
