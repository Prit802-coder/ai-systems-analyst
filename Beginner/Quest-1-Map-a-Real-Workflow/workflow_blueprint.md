Online Food Ordering and Delivery: Business Process Map Blueprint

Assumptions: payment is prepaid only (no cash on delivery). All time limits (restaurant acceptance window, partner response window, retry limits, customer wait time) are configurable business rules to confirm with the business. This is a generic industry model, not the internal design of any specific company.

1. Executive Summary

What the process does: It takes a customer's food order from app launch to a delivered, paid, settled order. It coordinates the customer, the platform's systems, the restaurant and kitchen, and a delivery partner.

Start: Customer opens the app.

End states (5):

E01: Area not serviceable
E02: Order cancelled, payment failed
E03: Order cancelled and refunded
E04: Failed delivery, customer unavailable
E05: Order completed

Business objectives:

Convert browsing into paid orders
Guarantee that every paid order is either delivered or refunded
Give the customer real-time visibility
Maintain restaurant and delivery-partner SLAs
Trigger correct settlement and payouts

Hand-offs: There are 69 (H01–H69). Each is tagged to the step where it occurs.

2. Stakeholders and Systems

Lane	Stakeholder / System	Type	Role
L1	Customer	Human	Browses, orders, pays, receives food, rates
L2	Food Delivery Mobile App	System	Customer interface: displays, collects input, shows notifications and live map
L3	Backend / Order Management System (OMS)	System	Order lifecycle and statuses, pricing, validation, notifications, refunds, settlement triggers
L4	Payment Gateway	External system	Authenticates and processes payments and refunds (card, UPI, wallet, net banking)
L5	Restaurant / Restaurant Manager	Human + dashboard	Accepts or rejects orders, sets prep time, hands food to partner
L6	Kitchen Staff	Human + kitchen display or printer	Receives ticket, prepares, packs, marks ready
L7	Delivery Management System (DMS)	System	Partner matching, assignment, task lifecycle, live tracking, ETA, earnings
L8	Delivery Partner	Human + partner app	Accepts delivery, picks up, delivers, collects OTP

Supporting services:

Maps / geolocation: address lookup, distance, route, ETA, live GPS
Notification service: push, SMS and in-app alerts
Restaurant dashboard or tablet: order inbox, accept/reject, prep time, item stock toggles
Kitchen display system (KDS) or printer: order ticket (KOT)
Support console: escalation target for exception cases (S38, S57)

3. End-to-End Process Explanation

Discovery (S01–S14): The customer logs in and confirms a location. The system checks serviceability, shows restaurants, checks that the restaurant is open, loads a live menu, validates the cart, and calculates the bill.
Order and payment (S15–S22): The customer confirms and the order is created as "Payment Pending". The gateway authenticates and processes payment. Failure leads to retry or cancellation. Success confirms the order.
Restaurant confirmation (S23–S30): The restaurant has a time window to accept. Rejection or timeout triggers cancellation and refund. Acceptance triggers three parallel actions: customer notification, kitchen ticket, and delivery dispatch.
Preparation (S32–S36): The kitchen checks it can fulfil the order, prepares, packs, and marks it ready. If it cannot fulfil, the order is cancelled and refunded.
Dispatch (S31, S37–S43): The DMS finds and assigns a partner. If there are no partners after the retry limit, the order is cancelled and refunded. If a partner declines, matching re-runs.
Pickup and delivery (S44–S61): The partner reaches the restaurant, picks up, and tracks live to the customer. The customer shares an OTP, and the partner hands over the order. If the customer is unavailable, the partner waits and then marks the order failed.
Closure (S60–S64): The delivery task closes, the invoice is generated, settlement is triggered, and the customer rates the order.

4. Swimlane-by-Swimlane Workflow

Steps per lane (H = human action, A = automated system action):

Lane	Steps
L1 Customer	S01 H, S06 H, S10 H, S15 H, S18 H, D05, D11, S58 H, S63 H
L2 Mobile App	S02, S04, S05, S08, S09, S12, S14, S23, S26, S30, S43, S50, S54, S62 (all A)
L3 Backend / OMS	S03, D01, S07, D02, S11, D03, S13, S16, S20, S21, S22, S25, S29, S36, S38, S42, S49, S57, S61, S64
L4 Payment Gateway	S17, S19, D04, S27 (all A)
L5 Restaurant	S24 H, D06, S28 H, S33 H, S46 H
L6 Kitchen	S32 H, D07, S34 H, S35 H
L7 DMS	S31, D08, S37, D09, S39, S41, S48, S52, S60 (all A)
L8 Delivery Partner	S40 H, D10, S44 H, S45 H, S47 H, S51 H, S53 H, S55 H, D12, S56 H, S59 H
Master Flow Table

Pos format: L = lane, A = normal row, B = exception row, C = column. Example: L3B·C21 is Lane 3, exception row, column 21. Type: H = human, A = automated. Decisions are marked D.

STEP ID	SWIMLANE · POS	PROCESS / DECISION (exact box text)	INPUT	OUTPUT	NEXT STEP	HAND-OFF LABEL
START	L1A·C01	START: Customer opens app	–	App session	S01	–
S01 H	L1A·C02	Log in and confirm delivery location	Credentials/OTP, GPS or saved address	Login + location	S02	H01 Login and location
S02 A	L2A·C03	Send serviceability request	Customer ID, location	Request	S03	H02 Serviceability request
S03 A	L3A·C04	Fetch serviceable restaurants, menus, offers, ETA	Request	Restaurant data set	D01	–
D01	L3A·C05	Restaurants available at location?	Data set	Result	YES→S05, NO→S04	YES: H04 Restaurant data / NO: H03 No-service response
S04 A	L2B·C05	Show "No restaurants in your area"	H03	Message	E01	–
E01	L2B·C06	END: Area not serviceable	–	–	–	–
S05 A	L2A·C06	Display restaurant list (rating, ETA, open/closed)	H04	Restaurant list	S06	H05 Restaurant list shown
S06 H	L1A·C07	Browse and select restaurant	List	Restaurant choice	S07	H06→H07 Restaurant selected / Menu request
S07 A	L3A·C08	Check restaurant status and load live menu	Restaurant ID	Status + menu	D02	–
D02	L3A·C09	Restaurant open and accepting orders?	Status	Result	YES→S09, NO→S08	YES: H09 Menu data / NO: H08 Closed notice
S08 A	L2B·C09	Show "Restaurant closed" with alternatives	H08	Message	S06	H05 Alternatives shown (reuse)
S09 A	L2A·C10	Display menu with live availability	H09	Menu	S10	H10 Menu shown
S10 H	L1A·C11	Select items, quantity, customisations; add to cart	Menu	Cart	S11	H11→H12 Cart / Validation request
S11 A	L3A·C12	Validate cart (availability, price, restaurant status)	Cart	Validation result	D03	–
D03	L3A·C13	All cart items available?	Result	Result	YES→S13, NO→S12	NO: H13 Unavailable items
S12 A	L2B·C13	Show unavailable items; prompt cart change	H13	Prompt	S10	H14 Change-cart prompt
S13 A	L3A·C14	Calculate bill (items, taxes, delivery fee, discounts)	Valid cart	Bill	S14	H15 Bill breakdown
S14 A	L2A·C15	Display order summary	H15	Summary	S15	H16 Order summary shown
S15 H	L1A·C16	Review order, apply coupon, choose payment method, tap Place Order	Summary	Order confirmation	S16	H17→H18 Order confirmation / Order request
S16 A	L3A·C17	Create order (Order ID, status Payment Pending), lock price, request payment	Order request	Order record + payment request	S17	H19 Payment request
S17 A	L4A·C18	Start payment session; send authentication challenge	Payment request	Auth challenge	S18	H20 Authentication challenge
S18 H	L1A·C19	Authenticate payment (OTP / UPI PIN / biometric)	Challenge	Credentials	S19	H21 Payment authentication
S19 A	L4A·C20	Process payment with bank / UPI / card network	Credentials	Payment result	D04	–
D04	L4A·C21	Payment successful?	Result	Result	YES→S22, NO→S20	YES: H23 Payment success / NO: H22 Payment failure
S20 A	L3B·C21	Record failure; set Payment Failed; notify customer	H22	Failed status + notice	D05	H24 Payment-failed notice
D05	L1B·C22	Retry payment?	Notice	Decision	YES→S15, NO→S21	YES: H25 Retry request / NO: H26 Cancel decision
S21 A	L3B·C23	Cancel order (Cancelled – Payment Failed); release price lock	H26	Cancelled order	E02	H27 Cancellation notice
E02	L3B·C24	END: Order cancelled, payment failed	–	–	–	–
S22 A	L3A·C22	Set Paid – Confirmed; issue receipt; notify App and Restaurant	H23	Confirmed order	S23 and S24 (parallel)	H28 Order confirmation and receipt (→S23); H29 New order alert (→S24)
S23 A	L2A·C23	Show "Order placed – awaiting restaurant"	H28	Status screen	S30 (dotted)	–
S24 H	L5A·C23	Review new order on dashboard	H29	Review	D06	–
D06	L5A·C24	Restaurant accepts within time limit?	Review	Decision	YES→S28, NO→S25	NO: H30 Rejection / timeout
S25 A	L3B·C25	Set Cancelled – Restaurant; trigger refund; cancel any active delivery task	H30 or H39	Cancelled order	S26 and S27 (parallel)	H31 Cancellation and refund notice (→S26); H32 Refund request (→S27)
S26 A	L2B·C26	Show cancellation and refund details	H31	Message	E03	–
S27 A	L4B·C27	Process refund to original payment method	H32	Refund	E03	H33 Refund credited
E03	L4B·C28	END: Order cancelled, refunded	–	–	–	–
S28 H	L5A·C25	Accept order, set prep time, release to kitchen	Order	Acceptance	S29 and S32 (parallel)	H34 Acceptance and prep time (→S29); H35 Order ticket (→S32)
S29 A	L3A·C26	Record acceptance; set Accepted; update ETA; trigger dispatch	H34	Updated order	S30 and S31 (parallel)	H36 Accepted and ETA (→S30); H37 Delivery request (→S31)
S30 A	L2A·C27	Show "Order accepted – being prepared" with ETA	H36	Status	S43	–
S31 A	L7A·C27	Create delivery request; search nearby available partners	H37	Candidate list	D08	–
S32 H	L6A·C26	Receive order ticket; check ingredients and capacity	H35	Check result	D07	–
D07	L6A·C27	All items can be prepared?	Check result	Result	YES→S34, NO→S33	NO: H38 Stock-out report
S33 H	L5B·C27	Report item cannot be fulfilled; request cancellation	H38	Cancel request	S25	H39 Cannot-fulfil notice
S34 H	L6A·C28	Prepare food	Ticket	Cooked food	S35	–
S35 H	L6A·C29	Quality-check, pack, seal, label; mark Ready	Cooked food	Packed order + Ready flag	S36	H40 Ready flag
S36 A	L3A·C30	Set Ready for Pickup; alert restaurant counter and DMS	H40	Status	S46	H41 Ready for pickup alert
D08	L7A·C28	Delivery partner available?	Candidates	Result	YES→S39, NO→S37	–
S37 A	L7B·C28	Widen search radius; retry after interval	–	Retry	D09	–
D09	L7B·C29	Retry limit reached?	Retry count	Result	NO→S31, YES→S38	YES: H42 No-partner result
S38 A	L3B·C30	Cancel order (No delivery partner); trigger refund; alert restaurant/kitchen to stop; flag support	H42	Cancelled order	S26 and S27	H31 and H32 (reuse)
S39 A	L7A·C29	Send assignment request to best-matched partner	Candidate	Request	S40	H43 Assignment request
S40 H	L8A·C30	Review delivery request in partner app	H43	Decision input	D10	–
D10	L8A·C31	Partner accepts within time limit?	Decision input	Decision	YES→S41, NO→S31	YES: H45 Acceptance / NO: H44 Decline or timeout
S41 A	L7A·C32	Confirm assignment; lock partner; share pickup details and route	H45	Assigned task	S42 and S44 (parallel)	H46 Assignment confirmed (→S42); H47 Pickup details and route (→S44)
S42 A	L3A·C33	Set Partner Assigned; send partner details and ETA	H46	Status	S43	H48 Partner details and ETA
S43 A	L2A·C34	Show partner name, contact, ETA, map	H48	Tracking screen	S50	–
S44 H	L8A·C33	Navigate to restaurant	H47	En route	S45	–
S45 H	L8A·C34	Arrive; mark Reached Restaurant; quote Order ID	–	Arrival	S46	H49 Arrival and Order ID
S46 H	L5A·C35	Verify Order ID and partner; hand over packed order (waits for S36 and S45)	H41, H49	Handed-over order	S47	H50 Packed order
S47 H	L8A·C36	Check items and seal; mark Picked Up	H50	Pickup record	S48 and S51 (parallel)	H51 Pickup confirmed (→S48)
S48 A	L7A·C37	Set Out for Delivery; start live tracking	H51	Status	S49	H52 Out-for-delivery status
S49 A	L3A·C38	Update order status; send notification	H52	Status + notice	S50	H53 Status notification
S50 A	L2A·C39	Show live tracking map, ETA, notifications	H53, H55	Live view	S54	–
S51 H	L8A·C38	Travel to customer address using navigation	–	En route	S53 (and S52 for GPS)	H54 Live GPS (→S52)
S52 A	L7B·C39	Stream partner GPS; recalculate ETA	H54	Location + ETA	S50	H55 Location and ETA update
S53 H	L8A·C40	Arrive; tap Reached Customer	–	Arrival event	S54	H56 Arrival event
S54 A	L2A·C41	Notify customer: partner has arrived (show delivery OTP)	H56	Alert	D11	H57 Arrival alert
D11	L1A·C42	Customer available to receive?	Alert	Decision	YES→S58, NO→S55	NO: H58 Contact attempt
S55 H	L8B·C42	Call customer; wait up to configured waiting time	H58	Contact result	D12	–
D12	L8B·C43	Customer reachable within waiting time?	Contact result	Decision	YES→S58, NO→S56	YES: H59 Contact established
S56 H	L8B·C44	Mark Customer Unreachable; attach call log	–	Failure report	S57	H61 Unreachable report
S57 A	L3B·C45	Close order (Failed – Customer Unavailable); apply policy; release partner	H61	Closed order	E04	H62 Failed-delivery notice
E04	L3B·C46	END: Failed delivery, customer unavailable	–	–	–	–
S58 H	L1A·C43	Come to delivery point; share delivery OTP	Alert / contact	OTP	S59	H60 Delivery OTP
S59 H	L8A·C44	Verify OTP; hand over order; mark Delivered	OTP	Delivery record	S60	H64 Delivered confirmation (plus dashed H63 to S58)
S60 A	L7A·C45	Close delivery task; release partner; record earnings	H64	Closed task	S61	H65 Task closed
S61 A	L3A·C46	Set Delivered; generate invoice; trigger restaurant settlement	H65	Invoice + status	S62	H66 Delivered and invoice
S62 A	L2A·C47	Show delivery confirmation, invoice, rating prompt	H66	Screen	S63	H67 Rating prompt
S63 H	L1A·C48	Rate restaurant and delivery partner (optional)	Prompt	Ratings	S64	H68 Ratings
S64 A	L3A·C49	Store feedback; update ratings; close order	H68	Closed order	E05	H69 Settlement / payout trigger
E05	L3A·C50	END: Order completed	–	–	–	–

5. Decision and Exception Paths

Decision register
ID	Question	YES →	NO →	Failure handling
D01	Restaurants available at location?	S05	S04 → E01	Customer may change the address and restart at S01
D02	Restaurant open and accepting orders?	S09	S08 → S06	Alternatives are shown; no order exists yet
D03	All cart items available?	S13	S12 → S10	Loop until the cart is valid or the customer abandons
D04	Payment successful?	S22	S20 → D05	If the gateway status is unknown, hold the order as "Payment Pending – Verifying" and wait for the callback or poll. A debit without a confirmed order is auto-refunded by reconciliation
D05	Retry payment?	S15	S21 → E02	Retries are capped by a configured limit; after the cap treat as NO
D06	Restaurant accepts within time limit?	S28	S25 → S26 + S27 → E03	A timeout counts as NO; the full amount is refunded
D07	All items can be prepared?	S34	S33 → S25	If a partner is already assigned, S25 cancels the delivery task and releases the partner
D08	Delivery partner available?	S39	S37 → D09	Search radius widens on each retry
D09	Retry limit reached?	S38	S31 (re-search)	S38 cancels, refunds, alerts the restaurant to stop, and flags support. Compensation to the restaurant for food already made follows policy
D10	Partner accepts within time limit?	S41	S31 (exclude that partner)	A timeout counts as a decline
D11	Customer available to receive?	S58	S55	–
D12	Customer reachable within waiting time?	S58	S56 → S57 → E04	Refund and compensation follow the failed-delivery policy; the partner is released
Cross-cutting exceptions

These are not drawn in the main map. Document them as sub-processes or notes:

Partner cancels after assignment: return to S31 and re-match.
Partner delayed or restaurant slow: ETA recalculation (S52) and customer notification.
Wrong or missing item: post-delivery support ticket and partial refund.
Customer cancels after confirmation: policy-based refund.

6. Hand-Off Register

ID	Sender → Receiver	Information / task transferred	Trigger
H01	Customer → App	Credentials/OTP, delivery location	Customer taps Login / confirms address
H02	App → Backend	Customer ID, location, serviceability request	Location confirmed
H03	Backend → App	"No service" response	D01 = NO
H04	Backend → App	Restaurant list, ratings, ETA, offers	D01 = YES
H05	App → Customer	Restaurant list (or alternatives) displayed	Data received (or S08)
H06	Customer → App	Selected restaurant	Customer taps a restaurant
H07	App → Backend	Menu request (restaurant ID)	H06 received
H08	Backend → App	Restaurant-closed notice	D02 = NO
H09	Backend → App	Menu with live availability and prices	D02 = YES
H10	App → Customer	Menu displayed	Menu received
H11	Customer → App	Items, quantities, customisations	Customer taps Add to Cart / View Cart
H12	App → Backend	Cart validation request	H11 received
H13	Backend → App	List of unavailable items	D03 = NO
H14	App → Customer	Prompt to modify cart	H13 received
H15	Backend → App	Bill breakdown (items, taxes, fee, discounts)	Bill calculated
H16	App → Customer	Order summary	H15 received
H17	Customer → App	Confirmed address, payment method, coupon	Customer taps Place Order
H18	App → Backend	Order request (customer ID, cart, address, method)	H17 received
H19	Backend → Payment Gateway	Payment request (amount, Order ID, method)	Order created
H20	Payment Gateway → Customer (via App)	Authentication challenge (OTP/PIN/biometric)	Payment session started
H21	Customer → Payment Gateway	Authentication credentials	Customer completes challenge
H22	Payment Gateway → Backend	Failure result and reason code	Payment fails
H23	Payment Gateway → Backend	Success result, transaction ID	Payment succeeds
H24	Backend → Customer (via App)	Payment-failed notice and retry option	Failure recorded
H25	Customer → Backend (via App)	Retry request (with method)	Customer taps Retry
H26	Customer → Backend (via App)	Cancel decision	Customer declines retry (or cap reached)
H27	Backend → App	Order-cancelled notice	Order cancelled
H28	Backend → App	Order confirmation and receipt	Payment confirmed
H29	Backend → Restaurant dashboard	New order (Order ID, items, instructions, payment status)	Payment confirmed
H30	Restaurant → Backend	Rejection or SLA timeout, reason	Manager rejects or window expires
H31	Backend → App	Cancellation and refund notice	Cancellation recorded
H32	Backend → Payment Gateway	Refund request (transaction ID, amount)	Cancellation recorded
H33	Payment Gateway → Customer	Refund credited to original method	Refund processed
H34	Restaurant → Backend	Acceptance and preparation time	Manager taps Accept
H35	Restaurant → Kitchen	Order ticket (KOT)	Manager releases to kitchen
H36	Backend → App	Accepted status and updated ETA	Acceptance recorded
H37	Backend → DMS	Delivery request (pickup, drop, prep time, order value)	Acceptance recorded
H38	Kitchen → Restaurant Manager	Stock-out or capacity report	D07 = NO
H39	Restaurant → Backend	Cannot-fulfil notice with reason	Manager confirms
H40	Kitchen → Backend	Ready flag	Kitchen marks Ready
H41	Backend → Restaurant counter / DMS	Ready-for-pickup alert	Ready flag received
H42	DMS → Backend	No-partner-found result	D09 = YES
H43	DMS → Delivery Partner	Assignment request (pickup, drop, payout estimate)	Match found
H44	Delivery Partner → DMS	Decline or timeout	Partner declines or window expires
H45	Delivery Partner → DMS	Acceptance	Partner taps Accept
H46	DMS → Backend	Assignment confirmed	Partner locked
H47	DMS → Delivery Partner	Pickup details, restaurant location, route	Assignment confirmed
H48	Backend → App	Partner name, contact, ETA	Status updated
H49	Delivery Partner → Restaurant	Arrival and Order ID	Partner reaches restaurant
H50	Restaurant → Delivery Partner	Packed order (physical)	ID verified and order ready
H51	Delivery Partner → DMS	Pickup confirmation	Partner taps Picked Up
H52	DMS → Backend	Out-for-delivery status	Pickup recorded
H53	Backend → App	Status notification	Status updated
H54	Delivery Partner → DMS	Live GPS	Continuous after pickup
H55	DMS → App	Location and recalculated ETA	Each GPS update
H56	Delivery Partner → App (via DMS, Backend)	Arrival event	Partner taps Reached Customer
H57	App → Customer	Arrival alert and delivery OTP	Arrival event received
H58	Delivery Partner → Customer	Call / contact attempt	D11 = NO
H59	Delivery Partner → Customer	Contact established	D12 = YES
H60	Customer → Delivery Partner	Delivery OTP	Customer at delivery point
H61	Delivery Partner → Backend (via DMS)	Unreachable report with call log	D12 = NO
H62	Backend → App / Restaurant / DMS	Failed-delivery notice	Order closed as failed
H63	Delivery Partner → Customer	Order handed over (physical)	OTP verified
H64	Delivery Partner → DMS	Delivered confirmation	Partner marks Delivered
H65	DMS → Backend	Delivery task closed	Task closed
H66	Backend → App	Delivered status and invoice	Status updated
H67	App → Customer	Rating prompt	Delivered screen shown
H68	Customer → Backend (via App)	Ratings and feedback	Customer submits
H69	Backend → Restaurant and Delivery Partner	Settlement / payout trigger	Order closed

7. Draw.io Layout Instructions

A. Orientation and canvas
Use horizontal swimlanes, with the flow running left to right.
Build three pages using File → Page Setup → Custom size. Each page uses the same eight lanes.
Page 1, "Order and Payment": START to S22, including E01 and E02. Columns C01–C24.
Page 2, "Confirmation, Kitchen, Dispatch": S23 to S43, including E03. Columns C23–C34. Renumber so C23 becomes column 1.
Page 3, "Pickup, Delivery, Closure": S44 to E05, including E04. Columns C33–C50. Renumber so C33 becomes column 1.
On page 2 and page 3, keep the original lane order. Use the global C numbers in the table as a relative guide and start the leftmost box at the left edge.
Turn on the grid at 10 px with snap to grid. Use font Arial 11 pt (9 pt for arrow labels).
B. Swimlanes (top to bottom, exact names)
Customer
Food Delivery Mobile App
Backend / Order Management System
Payment Gateway
Restaurant / Restaurant Manager
Kitchen Staff
Delivery Management System
Delivery Partner
Build one pool with 8 lanes. Lane header on the left (120 px wide), lane height 170 px.
Each lane has two rows: A (normal flow, upper) and B (exception, lower).
C. Shape sizes and placement
Process box: 120×56. Decision diamond: 120×80. Start/end: 100×40.
Column pitch: 130 px. Centre x = 120 + 130×(col−1) + 65.
Centre y = laneTop + 55 for row A, or laneTop + 120 for row B.
D. Exact box text
Write the step ID in bold on the first line, then the text from the "PROCESS / DECISION" column. Example: S12 / Show unavailable items; prompt cart change.
Write decisions exactly as listed in the table, ending with "?".
Start and end symbols: use the START and END text from the table.
E. Decisions and branches
Draw the diamond with one incoming arrow, then two outgoing arrows labelled YES and NO in bold.
Branch targets are in the Decision register (section 5).
Where NO sends the flow back to an earlier step (S08→S06, S12→S10, D05 YES→S15, D09 NO→S31, D10 NO→S31), route the arrow along a clear gap using an orthogonal connector.
F. Arrow connections
Draw one arrow per entry in the NEXT STEP column.
"(parallel)" means multiple arrows leave the same box at once. S46 waits for both S36 and S45, so show two arrows entering it and write "waits for S36 and S45" in the box.
Dotted arrows: S23→S30, S52→S50, and S59→S58 (H63).
G. Hand-off labels
Write the label from the HAND-OFF LABEL column on the arrow, at 9 pt italic with a white label background.
Arrows that stay inside one lane carry no label.
Cross-lane arrows always carry a label. Do not leave any cross-lane arrow unlabelled.
H. Off-page connectors

Use small circles labelled A–D:

A: S22 → S23 (H28) and S24 (H29)
B: S41 → S44 (H47)
C: S36 → S46 (H41)
D: S43 → S50 (no hand-off, same lane)
On each page, put the same letter in matching circles at the exit and at the entry.
I. Symbols and colours
Element	Style
Human action	Rounded rectangle
Automated system action	Sharp-cornered rectangle
Decision	Diamond, white fill, dark navy border (#1F3864, 2 pt)
Start	Green circle/terminator (#D5E8D4)
End	Terminator with thick red border
Normal flow	Solid dark arrow
Exception flow	Dashed red arrow (#B85450)
Notification / async	Dashed grey arrow (#666666)
Lane	Fill	Border
Customer	#DAE8FC	#6C8EBF
Mobile App	#D5E8D4	#82B366
Backend / OMS	#E1D5E7	#9673A6
Payment Gateway	#FFF2CC	#D6B656
Restaurant	#FFE6CC	#D79B00
Kitchen	#F8CECC	#B85450
DMS	#B1DDF0	#10739E
Delivery Partner	#E6E6E6	#666666
Exception-row boxes (row B) keep their lane fill but use a dashed red border.
Lane backgrounds: use a very light tint of each lane colour (or white) so boxes stand out.
J. Keeping the diagram clean
Place every box at its lane/row/column position and align on the grid.
Use orthogonal connectors with rounded corners. Avoid diagonal lines.
Keep arrow crossings to a minimum. Where a crossing is unavoidable, use a line-jump style.
Keep text to the exact wording; do not shorten box text.
Add a legend (symbol meanings, colour key) in the top-left or bottom-right of page 1.
Add a title block: process name, version, author, date.
Export to PDF with "Fit to 1 page wide" for presentation, and keep the .drawio file as the master.

8. Final Quality-Check Checklist

[ ] All 8 lanes are present, named exactly, and in the specified order.
[ ] Every step ID in the master table (START, S01–S64, D01–D12, E01–E05) appears exactly once.
[ ] Every non-terminal box has at least one outgoing arrow, and every box except START has an incoming arrow.
[ ] Every diamond has exactly two outgoing arrows labelled YES and NO.
[ ] Every cross-lane arrow carries an H-ID label that exists in the register (H01–H69).
[ ] The five end states (E01–E05) are present and each is reachable.
[ ] Human actions (rounded) and automated actions (square) are visually distinct.
[ ] Actions are in boxes and questions are in diamonds, with no mix-ups.
[ ] Exception paths use dashed red arrows and sit in row B where possible.
[ ] Parallel forks (S22, S25, S28, S29, S41, S47) show multiple outgoing arrows, and the S46 join is annotated.
[ ] Off-page connectors A–D match on both pages.
[ ] Legend, title block and version are present.
[ ] A neighbour can follow the diagram from START to E05 using only the page and the legend.

If you'd like this as an editable Claude Doc you can share or export to Word or PDF, I can generate it.