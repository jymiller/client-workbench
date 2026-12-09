// SPDX-License-Identifier: Apache-2.0 AND CC-BY-4.0
// Structure: Apache-2.0. Original example prose: CC-BY-4.0. See LICENSING.md.
/* Replace only with content you have permission to share. All entries below are invented. */
window.WORKBENCH = {
  studio: "Fieldnote Studio",
  pageTitle: "Fieldnote Studio · Client Workbench",
  exampleLabel: "FICTIONAL DEMO",
  exampleNote: "Every name, artifact and observation on this page is invented.",
  footer: "Fieldnote Studio / fictional demonstration",
  client: {
    name: "Paper Harbor",
    sector: "Fictional stationery shop",
    purpose: "Help an imaginary independent shop make its first-order journey easier to understand. This profile and every person below are invented.",
    goals: ["Explore a clearer first-order concept", "Agree what evidence a small pilot should collect"],
    people: ["Morgan · shop lead · approves scope and review decisions", "Rowan · operations contact · reviews delivery wording", "Alex · project designer · prepares concepts and records evidence"],
    agreements: ["One review checkpoint each week", "Record decisions and owners after each call", "Get a release decision before treating a target as committed"],
    success: ["A reviewed prototype with the key delivery question resolved", "An agreed pilot plan; no improvement claimed before measurement"]
  },
  title: "A clearer path to the first order.",
  summary: "A fictional service design engagement for Paper Harbor, an imaginary stationery shop. This week: reviewing a small prototype before deciding what to build.",
  status: "Prototype review", updated: "Demo snapshot · 9 December 2026",
  metrics: [{label:"Focus",value:"First-order journey"},{label:"Current cycle",value:"02 / Prototype"},{label:"Next checkpoint",value:"11 Dec · review"}],
  release: "Release status: no production release confirmed. The 18 December launch date is a planning target, dependent on review and implementation.",
  deliverables: [
    {date:"09 Dec 2026",title:"Order journey prototype",visibility:"Shared",description:"An interactive concept for a shorter order form.",usage:"Presented in a fictional review; two reviewers walked through the concept. No production usage.",outcome:"Reviewers identified one unclear delivery label. Impact on completion rate remains unknown.",evidence:"E-03 · invented review note, 9 Dec: 2 reviewers, one 20-minute walkthrough; no analytics collected."},
    {date:"08 Dec 2026",title:"Copy options",visibility:"Available",description:"Three alternative ways to explain delivery timing.",usage:"Added to the fictional shared folder. No confirmed opens or feedback.",outcome:"No observed outcome yet. Accessibility in a folder does not establish use.",evidence:"E-02 · invented availability log, 8 Dec; receipt and usage unverified."},
    {date:"07 Dec 2026",title:"Measurement sketch",visibility:"Prepared internally",description:"A draft event list for a possible pilot.",usage:"Used only for internal planning; not sent to the fictional client.",outcome:"Draft identifies missing instrumentation. No client or customer impact measured.",evidence:"E-01 · invented internal checklist, 7 Dec; draft only."}
  ],
  stages: [
    {id:"before",label:"Before",title:"The starting question",asset:"assets/before.svg",alt:"Fictional starting form with name, product, delivery and notes in one long column.",caption:"A newly drawn starting concept, not a screenshot of a real client system. Question: can clearer grouping help people understand the order?"},
    {id:"during",label:"During",title:"A concept to discuss",asset:"assets/during.svg",alt:"Fictional prototype grouped into choose a set and choose delivery, with a review annotation.",caption:"The fictional review flagged the phrase ‘dispatch window’ as unclear. This prototype was discussed, not released."},
    {id:"result",label:"Result",title:"A revised prototype",asset:"assets/result.svg",alt:"Fictional revised form using delivery date, with a prototype only label.",caption:"The label was revised to ‘delivery date’. This is a prototype result only. There is no confirmed production release or measured customer improvement."}
  ],
  relationship: {
    cards: [
      {title:"Room to think together",asset:"assets/relationship-room.svg",alt:"Original fictional illustration of a meeting table with three chairs and a shared sketch.",caption:"An invented visual note about making space for questions. No real location or client photograph.",},
      {title:"A shared destination",asset:"assets/relationship-map.svg",alt:"Original fictional diagram of three paths meeting at a single review point.",caption:"An invented reminder to agree the next decision before expanding the work.",},
      {title:"Small steps, clear owners",asset:"assets/relationship-board.svg",alt:"Original fictional planning board with three cards labelled Ask, Try and Learn.",caption:"An invented planning image. The cards describe a discussion, not completed outcomes.",}
    ],
    nextReview: {title:"Next review · 11 Dec · time to agree",detail:"Review the revised delivery wording and decide whether to plan a pilot."},
    earlier: ["Agree a small first-order scope before exploring repeat orders", "Collect the delivery questions that need review"],
    parked: ["Repeat-order concept — revisit after the first cycle", "Production analytics — waiting for an agreed pilot plan"],
    facts: ["Paper Harbor and every person here are fictional", "This cycle contains prototypes, not a production release", "No customer measurement has been collected", "No live client systems are connected"]
  },
  calls: [{date:"09 Dec · 20 min",title:"Prototype walkthrough",decision:"Decision: clarify delivery wording before another review.",evidence:"Fictional call summary E-03; no recording or external link."},{date:"04 Dec · 30 min",title:"Scope check",decision:"Decision: focus the concept on the first order, with repeat orders outside this cycle.",evidence:"Fictional decision note H-01."},{date:"02 Dec · 25 min",title:"Questions for discovery",decision:"Decision: keep delivery timing as an open question until tested.",evidence:"Invented conversation note H-00; no customer research claimed."},{date:"30 Nov · 15 min",title:"Working agreement",decision:"Decision: use one weekly checkpoint and assign an owner to each next step.",evidence:"Invented planning note R-02."},{date:"27 Nov · 20 min",title:"Getting acquainted",decision:"Decision: sketch a small project before choosing a pilot.",evidence:"Invented introduction note R-01."}],
  next: [{owner:"Designer",task:"Revise the delivery label",due:"10 Dec",state:"In progress"},{owner:"Shop lead",task:"Review the revised prototype",due:"11 Dec",state:"Planned"},{owner:"Project lead",task:"Agree pilot measures and release decision",due:"14 Dec",state:"Planned"}],
  questions: [{question:"Do first-time buyers understand delivery timing?",target:"Target: 4 of 5 pilot participants explain it correctly.",observed:"Observed: no pilot run yet.",evidence:"Evidence needed: consented pilot notes and a defined comprehension prompt."},{question:"Does the revised flow reduce abandoned orders?",target:"Target: establish a baseline before choosing an improvement goal.",observed:"Observed: no baseline or live experiment available.",evidence:"Evidence needed: agreed event definitions, baseline period and comparable pilot data."}],
  history: [{date:"04 Dec 2026",title:"Discovery boundary agreed",text:"H-01 · Fictional scope note: one first-order concept. No release commitment."},{date:"02 Dec 2026",title:"Initial questions gathered",text:"H-00 · Fictional kickoff note: delivery timing identified as a question to investigate, not a proven customer problem."}]
};

// Client-first review revision. These are recorded demo events, not live integrations.
window.WORKBENCH.pageTitle = "Paper Harbor · Client Workbench";
window.WORKBENCH.footer = "Paper Harbor / fictional client workspace";
window.WORKBENCH.client.contacts = [
  {name:"Morgan",role:"Shop lead",initials:"M",context:"Approves the scope and the next review decision.",question:"Is the delivery wording clear enough to take into a small pilot?"},
  {name:"Rowan",role:"Operations",initials:"R",context:"Checks that the delivery promise matches the shop's process.",question:"Does the revised label describe what the shop can actually promise?"},
  {name:"Casey",role:"Customer experience",initials:"C",context:"Brings questions people may ask while placing a first order.",question:"What would a first-time buyer still need explained?"}
];
window.WORKBENCH.conversationEvents = [{
  id:"review-09-dec", occurredAt:"2026-12-09T10:00:00Z",dateLabel:"09 Dec · 20 min",shortDate:"9 Dec",title:"Prototype walkthrough",
  decision:"Agreed: clarify delivery wording before the next review.",
  evidence:"E-03 · Fictional review note. Two reviewers walked through a prototype; no live usage or analytics.",
  nextTopic:"Is the delivery wording clear enough to test?",
  topicShort:"Delivery wording review",
  nextReview:{title:"Prototype review · 11 Dec",detail:"Time to agree. Review the revised wording, then decide whether to plan a small pilot."},
  priorities:[
    {title:"Send the revised delivery wording",due:"10 Dec",state:"In progress",detail:"Bring the clearer label and the reason for the change. This is preparation for review, not a release.",target:"#viewer",link:"Open the prototype"},
    {title:"Walk through the updated prototype",due:"11 Dec",state:"To prepare",detail:"Keep the walkthrough focused on the first-order journey and the unresolved delivery question.",target:"#viewer",link:"Review before / during / result"},
    {title:"Propose the pilot measures",due:"14 Dec",state:"Planned",detail:"Agree what to observe before making any claim about improved completion or customer understanding.",target:"#outcomes",link:"See the outcome questions"}
  ]
}];
window.WORKBENCH.relationship.cards = [{title:"Paper Harbor",asset:"assets/paper-harbor-storefront-team-v2.png",alt:"AI-generated fictional photograph of the Paper Harbor stationery storefront and three invented team members talking outside.",caption:"Fictional client · AI-generated photo."}];
