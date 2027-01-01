"""Z3 trial of 2026-12-28: two translations of one contract, compared and searched for contradictions.
Results and limits: 2026-12-28-z3-trial.md. Needs z3-solver 5.5.0. Run: python3 -B THIS [seconds]; LINK=1 adds the fact that a refused request does nothing.
Downloaded nothing; the vocabulary is Claude's (ideation), the translations are verbatim model output."""
VOC = r'''; one request r takes the stored data from state (before r) to state (after r)
(declare-sort Req) (declare-sort State) (declare-sort Bike) (declare-sort Res)
(declare-sort Period) (declare-sort Loc) (declare-sort Info)
(declare-datatypes () ((Kind check_availability rent cancel check_discount)))
(declare-datatypes () ((CType individual business)))
(declare-datatypes () ((Rule by_weight by_temperature by_incidents by_value by_duration)))
(declare-datatypes () ((Reason not_available unknown_bike unknown_reservation missing_information bad_period start_in_past already_cancelled already_started)))
(declare-datatypes () ((Field f_id f_bike f_customer f_period f_location f_value f_discount f_status)))
(declare-datatypes () ((Item i_available i_not_available i_full_reservation i_status_cancelled i_discount_percentage i_discount_amount i_reason)))
; time: whole minutes. money: whole cents. weight: kg
(declare-fun p_start (Period) Int) (declare-fun p_end (Period) Int)
(declare-fun ctype (Info) CType)
(declare-fun bike_exists (Bike) Bool) (declare-fun weight (Bike) Real) (declare-fun hourly_cents (Bike) Int)
; stored reservations
(declare-fun exists_in (State Res) Bool) (declare-fun cancelled (State Res) Bool)
(declare-fun res_bike (State Res) Bike) (declare-fun res_period (State Res) Period)
(declare-fun res_info (State Res) Info) (declare-fun res_loc (State Res) Loc)
(declare-fun res_value (State Res) Int) (declare-fun res_pct (State Res) Int) (declare-fun res_amount (State Res) Int)
(declare-fun available (State Bike Period) Bool)
; what a request says
(declare-fun before (Req) State) (declare-fun after (Req) State)
(declare-fun kind (Req) Kind) (declare-fun now (Req) Int) (declare-fun complete (Req) Bool)
(declare-fun q_bike (Req) Bike) (declare-fun q_period (Req) Period) (declare-fun q_info (Req) Info)
(declare-fun q_loc (Req) Loc) (declare-fun q_res (Req) Res)
; what the external systems say for a request
(declare-fun temp_obtained (Req) Bool) (declare-fun forecast_at_start (Req) Real)
(declare-fun incidents_obtained (Req) Bool)
(declare-fun incidents_reported (Req Int Int) Int) ; within so many metres of q_loc, in so many months before now
; what the system answers
(declare-fun accepted (Req) Bool) (declare-fun gives_reason (Req Reason) Bool)
(declare-fun says_available (Req) Bool) (declare-fun says_not_available (Req) Bool)
(declare-fun returned_res (Req) Res) (declare-fun returns (Req Field) Bool)
(declare-fun returns_discount (Req) Bool)
(declare-fun shows (Req Item) Bool) (declare-fun keeps_entries (Req) Bool)
; the quote worked out for a rent or check_discount request
(declare-fun value (Req) Int) (declare-fun counted_incidents (Req) Int)
(declare-fun qualifies (Req Rule) Bool) (declare-fun pct (Req Rule) Int)
(declare-fun granted_pct (Req) Int) (declare-fun amount (Req) Int)
'''

MAPTEXT = r'''R01=N11 R02=USM-08 R03=UX-06 R04=N03 R05=N04 R06=PRD-13 R07=N07 R08=DOM-26 R09=PRD-12 R10=DOM-23 R11=N01 R12=DOM-14 R13=DOM-20 R14=N06 R15=USM-14 R16=PRD-04 R17=USM-16 R18=DOM-17 R19=N05 R20=USM-15 R21=N09 R22=PRD-05 R23=DOM-18 R24=DOM-19 R25=UX-08 R26=PRD-01 R27=PRD-11 R28=N08 R29=PRD-08 R30=PRD-07 R31=DOM-16 R32=N10 R33=USM-17 R34=N02 R35=USM-13 R36=UX-09 R37=DOM-21 R38=DOM-15 R39=PRD-02 R40=PRD-03 R41=DOM-11 R42=DOM-25 R43=DOM-12 R44=DOM-13 R45=PRD-10 R46=PRD-09 R47=N12 R48=USM-09 R49=USM-11 R50=USM-10 R51=UX-07 R52=PRD-06 R53=UX-05 R54=USM-12 R55=DOM-22 R56=DOM-24
'''

CLAUDE = r'''(define-fun T_R01 ((r Req)) Bool (let ((a (before r)) (x (q_res r))) (and (= (kind r) cancel) (exists_in a x) (not (cancelled a x)) (= (now r) (- (p_start (res_period a x)) 1)))))
(define-fun C_R01 ((r Req)) Bool (cancelled (after r) (q_res r)))
(define-fun T_R02 ((r Req)) Bool (let ((a (before r)) (q (q_period r))) (and (= (kind r) check_availability) (exists ((x Res)) (and (exists_in a x) (not (cancelled a x)) (= (res_bike a x) (q_bike r)) (< (p_start (res_period a x)) (p_end q)) (< (p_start q) (p_end (res_period a x))))))))
(define-fun C_R02 ((r Req)) Bool (says_not_available r))
(define-fun T_R03 ((r Req)) Bool (and (= (kind r) rent) (accepted r)))
(define-fun C_R03 ((r Req)) Bool (shows r i_full_reservation))
(define-fun T_R04 ((r Req)) Bool (and (= (kind r) rent) (= (ctype (q_info r)) business) (>= (- (p_end (q_period r)) (p_start (q_period r))) 2880)))
(define-fun C_R04 ((r Req)) Bool (= (granted_pct r) 20))
(define-fun T_R05 ((r Req)) Bool (and (= (kind r) check_discount) (not (available (before r) (q_bike r) (q_period r)))))
(define-fun C_R05 ((r Req)) Bool (and (returns_discount r) (= (granted_pct r) 0)))
; R06 NOT TRANSLATABLE: no symbol for an API or for other systems calling it
(define-fun T_R07 ((r Req)) Bool (and (or (= (kind r) rent) (= (kind r) check_discount)) (= (ctype (q_info r)) individual) (>= (weight (q_bike r)) 36.0)))
(define-fun C_R07 ((r Req)) Bool (and (qualifies r by_weight) (= (pct r by_weight) 25)))
(define-fun T_R08 ((r Req)) Bool (or (= (kind r) rent) (= (kind r) check_discount)))
(define-fun C_R08 ((r Req)) Bool (let ((d (- (* 100 (amount r)) (* (granted_pct r) (value r))))) (and (<= (- 50) d) (<= d 50))))
; R09 NOT TRANSLATABLE: vocabulary has outcomes of external calls, not where the data is obtained from
(define-fun T_R10 ((r Req)) Bool (and (or (= (kind r) rent) (= (kind r) check_discount)) (= (ctype (q_info r)) business) (>= (value r) 10000)))
(define-fun C_R10 ((r Req)) Bool (and (qualifies r by_value) (= (pct r by_value) 5)))
(define-fun T_R11 ((r Req)) Bool (and (= (kind r) cancel) (accepted r)))
(define-fun C_R11 ((r Req)) Bool (not (exists_in (after r) (q_res r))))
(define-fun T_R12 ((r Req)) Bool true)
(define-fun C_R12 ((r Req)) Bool (let ((a (before r)) (b (after r))) (forall ((x Res)) (=> (and (exists_in a x) (exists_in b x)) (and (= (res_value b x) (res_value a x)) (= (res_pct b x) (res_pct a x)) (= (res_amount b x) (res_amount a x)))))))
(define-fun T_R13 ((r Req)) Bool (or (= (kind r) rent) (= (kind r) check_discount)))
(define-fun C_R13 ((r Req)) Bool (= (counted_incidents r) (incidents_reported r 1000 12)))
(define-fun T_R14 ((r Req)) Bool (let ((a (before r))) (and (= (kind r) rent) (exists ((x Res)) (and (exists_in a x) (not (cancelled a x)) (= (res_bike a x) (q_bike r)) (= (p_end (res_period a x)) (p_start (q_period r))))))))
(define-fun C_R14 ((r Req)) Bool (and (not (accepted r)) (gives_reason r not_available)))
(define-fun T_R15 ((r Req)) Bool (and (= (kind r) cancel) (accepted r)))
(define-fun C_R15 ((r Req)) Bool (let ((a (before r)) (b (after r)) (x (q_res r))) (and (= (returned_res r) x) (forall ((f Field)) (returns r f)) (cancelled b x) (= (res_bike b x) (res_bike a x)) (= (res_period b x) (res_period a x)) (= (res_info b x) (res_info a x)) (= (res_loc b x) (res_loc a x)) (= (res_value b x) (res_value a x)) (= (res_pct b x) (res_pct a x)) (= (res_amount b x) (res_amount a x)))))
(define-fun T_R16 ((r Req)) Bool (ite (= (kind r) cancel) (not (exists_in (before r) (q_res r))) (not (bike_exists (q_bike r)))))
(define-fun C_R16 ((r Req)) Bool (and (not (accepted r)) (gives_reason r (ite (= (kind r) cancel) unknown_reservation unknown_bike))))
(define-fun T_R17 ((r Req)) Bool (= (kind r) check_discount))
(define-fun C_R17 ((r Req)) Bool (returns_discount r))
(define-fun T_R18 ((r Req)) Bool (or (= (kind r) rent) (= (kind r) check_discount)))
(define-fun C_R18 ((r Req)) Bool (= (value r) (* (hourly_cents (q_bike r)) (div (+ (- (p_end (q_period r)) (p_start (q_period r))) 59) 60))))
(define-fun T_R19 ((r Req)) Bool (and (= (kind r) check_discount) (not (temp_obtained r))))
(define-fun C_R19 ((r Req)) Bool (not (accepted r)))
(define-fun T_R20 ((r Req)) Bool (and (= (kind r) cancel) (not (accepted r))))
(define-fun C_R20 ((r Req)) Bool (let ((a (before r)) (b (after r)) (x (q_res r))) (and (= (exists_in b x) (exists_in a x)) (=> (exists_in a x) (and (= (cancelled b x) (cancelled a x)) (= (res_bike b x) (res_bike a x)) (= (res_period b x) (res_period a x)) (= (res_info b x) (res_info a x)) (= (res_loc b x) (res_loc a x)) (= (res_value b x) (res_value a x)) (= (res_pct b x) (res_pct a x)) (= (res_amount b x) (res_amount a x)))) (or (gives_reason r already_cancelled) (gives_reason r already_started)) (=> (gives_reason r already_cancelled) (cancelled a x)) (=> (gives_reason r already_started) (<= (p_start (res_period a x)) (now r))))))
(define-fun T_R21 ((r Req)) Bool (and (= (kind r) cancel) (accepted r)))
(define-fun C_R21 ((r Req)) Bool (let ((a (before r)) (b (after r)) (x (q_res r))) (and (exists_in b x) (= (res_pct b x) (res_pct a x)) (= (res_amount b x) (res_amount a x)))))
(define-fun T_R22 ((r Req)) Bool (or (not (complete r)) (and (not (= (kind r) cancel)) (<= (p_end (q_period r)) (p_start (q_period r))))))
(define-fun C_R22 ((r Req)) Bool (and (not (accepted r)) (=> (not (complete r)) (gives_reason r missing_information)) (=> (and (not (= (kind r) cancel)) (<= (p_end (q_period r)) (p_start (q_period r)))) (gives_reason r bad_period))))
(define-fun T_R23 ((r Req)) Bool (and (or (= (kind r) rent) (= (kind r) check_discount)) (= (ctype (q_info r)) individual) (>= (weight (q_bike r)) 15.0)))
(define-fun C_R23 ((r Req)) Bool (let ((k (to_int (- (weight (q_bike r)) 15.0)))) (and (qualifies r by_weight) (= (pct r by_weight) (ite (<= k 20) k 20)))))
(define-fun T_R24 ((r Req)) Bool (and (or (= (kind r) rent) (= (kind r) check_discount)) (= (ctype (q_info r)) individual) (< (forecast_at_start r) 10.0)))
(define-fun C_R24 ((r Req)) Bool (and (qualifies r by_temperature) (= (pct r by_temperature) 5)))
(define-fun T_R25 ((r Req)) Bool (= (kind r) check_discount))
(define-fun C_R25 ((r Req)) Bool (and (shows r i_discount_percentage) (shows r i_discount_amount)))
(define-fun T_R26 ((r Req)) Bool (and (= (kind r) check_availability) (complete r)))
(define-fun C_R26 ((r Req)) Bool (let ((v (available (before r) (q_bike r) (q_period r)))) (and (= (says_available r) v) (= (says_not_available r) (not v)))))
(define-fun T_R27 ((r Req)) Bool true)
(define-fun C_R27 ((r Req)) Bool (forall ((x Res)) (=> (exists_in (before r) x) (exists_in (after r) x))))
(define-fun T_R28 ((r Req)) Bool (and (or (= (kind r) rent) (= (kind r) check_discount)) (= (ctype (q_info r)) business) (< (- (p_end (q_period r)) (p_start (q_period r))) 2880)))
(define-fun C_R28 ((r Req)) Bool (= (granted_pct r) 0))
(define-fun T_R29 ((r Req)) Bool (and (= (kind r) check_discount) (complete r)))
(define-fun C_R29 ((r Req)) Bool (returns_discount r))
(define-fun T_R30 ((r Req)) Bool (let ((a (before r)) (x (q_res r))) (and (= (kind r) cancel) (exists_in a x) (or (cancelled a x) (<= (p_start (res_period a x)) (now r))))))
(define-fun C_R30 ((r Req)) Bool (let ((a (before r)) (x (q_res r))) (and (not (accepted r)) (=> (cancelled a x) (gives_reason r already_cancelled)) (=> (<= (p_start (res_period a x)) (now r)) (gives_reason r already_started)))))
(define-fun T_R31 ((r Req)) Bool true)
(define-fun C_R31 ((r Req)) Bool (let ((a (before r)) (b (after r))) (forall ((x Res)) (=> (and (exists_in a x) (not (cancelled a x)) (<= (p_start (res_period a x)) (now r))) (not (cancelled b x))))))
(define-fun T_R32 ((r Req)) Bool (and (or (= (kind r) rent) (= (kind r) check_discount)) (= (ctype (q_info r)) business)))
(define-fun C_R32 ((r Req)) Bool (<= (granted_pct r) 15))
(define-fun T_R33 ((r Req)) Bool (and (= (kind r) check_discount) (not (available (before r) (q_bike r) (q_period r)))))
(define-fun C_R33 ((r Req)) Bool (and (returns_discount r) (forall ((r2 Req)) (=> (and (= (kind r2) check_discount) (available (before r2) (q_bike r2) (q_period r2)) (= (q_bike r2) (q_bike r)) (= (q_period r2) (q_period r)) (= (q_info r2) (q_info r)) (= (q_loc r2) (q_loc r)) (= (now r2) (now r)) (= (complete r2) (complete r)) (= (temp_obtained r2) (temp_obtained r)) (= (forecast_at_start r2) (forecast_at_start r)) (= (incidents_obtained r2) (incidents_obtained r)) (= (counted_incidents r2) (counted_incidents r))) (and (= (granted_pct r) (granted_pct r2)) (= (amount r) (amount r2)))))))
(define-fun T_R34 ((r Req)) Bool true)
(define-fun C_R34 ((r Req)) Bool (let ((a (before r)) (b (after r))) (forall ((x Res)) (=> (and (exists_in a x) (not (cancelled a x)) (< (now r) (p_start (res_period a x))) (< (- (p_start (res_period a x)) (now r)) 60)) (not (cancelled b x))))))
(define-fun T_R35 ((r Req)) Bool (and (= (kind r) cancel) (accepted r)))
(define-fun C_R35 ((r Req)) Bool (let ((a (before r)) (x (q_res r))) (available (after r) (res_bike a x) (res_period a x))))
(define-fun T_R36 ((r Req)) Bool (not (accepted r)))
(define-fun C_R36 ((r Req)) Bool (and (shows r i_reason) (keeps_entries r)))
(define-fun T_R37 ((r Req)) Bool (and (or (= (kind r) rent) (= (kind r) check_discount)) (= (ctype (q_info r)) individual) (or (= (counted_incidents r) 3) (= (counted_incidents r) 4))))
(define-fun C_R37 ((r Req)) Bool (and (qualifies r by_incidents) (= (pct r by_incidents) 5)))
(define-fun T_R38 ((r Req)) Bool true)
(define-fun C_R38 ((r Req)) Bool (let ((a (before r)) (b (after r))) (forall ((x Res)) (=> (and (exists_in a x) (cancelled a x)) (and (exists_in b x) (cancelled b x) (= (res_bike b x) (res_bike a x)) (= (res_period b x) (res_period a x)) (= (res_info b x) (res_info a x)) (= (res_loc b x) (res_loc a x)) (= (res_value b x) (res_value a x)) (= (res_pct b x) (res_pct a x)) (= (res_amount b x) (res_amount a x)))))))
(define-fun T_R39 ((r Req)) Bool (and (= (kind r) rent) (complete r) (available (before r) (q_bike r) (q_period r))))
(define-fun C_R39 ((r Req)) Bool (let ((b (after r)) (x (returned_res r))) (and (exists_in b x) (not (exists_in (before r) x)) (= (res_bike b x) (q_bike r)) (= (res_period b x) (q_period r)) (= (res_info b x) (q_info r)) (= (res_loc b x) (q_loc r)) (forall ((f Field)) (returns r f)))))
(define-fun T_R40 ((r Req)) Bool (and (= (kind r) rent) (not (available (before r) (q_bike r) (q_period r)))))
(define-fun C_R40 ((r Req)) Bool (and (forall ((x Res)) (=> (exists_in (after r) x) (exists_in (before r) x))) (gives_reason r not_available)))
(define-fun T_R41 ((r Req)) Bool true)
(define-fun C_R41 ((r Req)) Bool (forall ((x Res)) (=> (and (exists_in (after r) x) (not (exists_in (before r) x))) (>= (p_start (res_period (after r) x)) (now r)))))
(define-fun T_R42 ((r Req)) Bool (or (= (kind r) rent) (= (kind r) check_discount)))
(define-fun C_R42 ((r Req)) Bool (ite (exists ((u Rule)) (qualifies r u)) (and (exists ((u Rule)) (and (qualifies r u) (= (granted_pct r) (pct r u)))) (forall ((u Rule)) (=> (qualifies r u) (<= (pct r u) (granted_pct r))))) (= (granted_pct r) 0)))
(define-fun T_R43 ((r Req)) Bool true)
(define-fun C_R43 ((r Req)) Bool (let ((b (after r))) (forall ((x Res) (y Res)) (=> (and (not (= x y)) (exists_in b x) (not (cancelled b x)) (exists_in b y) (not (cancelled b y)) (= (res_bike b x) (res_bike b y))) (not (and (< (p_start (res_period b x)) (p_end (res_period b y))) (< (p_start (res_period b y)) (p_end (res_period b x)))))))))
(define-fun T_R44 ((r Req)) Bool true)
(define-fun C_R44 ((r Req)) Bool (let ((b (after r))) (forall ((k Bike) (p Period)) (=> (and (bike_exists k) (< (p_start p) (p_end p))) (= (available b k p) (not (exists ((x Res)) (and (exists_in b x) (not (cancelled b x)) (= (res_bike b x) k) (< (p_start (res_period b x)) (p_end p)) (< (p_start p) (p_end (res_period b x)))))))))))
(define-fun T_R45 ((r Req)) Bool (and (or (= (kind r) rent) (= (kind r) check_discount)) (or (not (temp_obtained r)) (not (incidents_obtained r)))))
(define-fun C_R45 ((r Req)) Bool (and (=> (not (temp_obtained r)) (not (qualifies r by_temperature))) (=> (not (incidents_obtained r)) (not (qualifies r by_incidents)))))
(define-fun T_R46 ((r Req)) Bool (= (kind r) rent))
(define-fun C_R46 ((r Req)) Bool (forall ((r2 Req)) (=> (and (= (kind r2) check_discount) (= (q_bike r2) (q_bike r)) (= (q_period r2) (q_period r)) (= (q_info r2) (q_info r)) (= (q_loc r2) (q_loc r)) (= (value r2) (value r)) (= (temp_obtained r2) (temp_obtained r)) (= (forecast_at_start r2) (forecast_at_start r)) (= (incidents_obtained r2) (incidents_obtained r)) (= (counted_incidents r2) (counted_incidents r))) (forall ((u Rule)) (and (= (qualifies r u) (qualifies r2 u)) (=> (qualifies r u) (= (pct r u) (pct r2 u))))))))
(define-fun T_R47 ((r Req)) Bool (and (or (= (kind r) rent) (= (kind r) check_discount)) (= (ctype (q_info r)) individual) (< (weight (q_bike r)) 16.0)))
(define-fun C_R47 ((r Req)) Bool (<= (granted_pct r) 10))
(define-fun T_R48 ((r Req)) Bool (exists ((x Res)) (and (exists_in (after r) x) (not (exists_in (before r) x)))))
(define-fun C_R48 ((r Req)) Bool (and (exists_in (after r) (returned_res r)) (not (exists_in (before r) (returned_res r))) (returns r f_id) (returns r f_bike) (returns r f_customer) (returns r f_period) (returns r f_location) (returns r f_value) (returns r f_discount) (returns r f_status)))
(define-fun T_R49 ((r Req)) Bool (and (= (kind r) rent) (< (p_start (q_period r)) (now r))))
(define-fun C_R49 ((r Req)) Bool (and (not (accepted r)) (gives_reason r start_in_past)))
(define-fun T_R50 ((r Req)) Bool (and (= (kind r) rent) (exists ((r2 Req)) (and (not (= r2 r)) (= (kind r2) rent) (= (now r2) (now r)) (= (q_bike r2) (q_bike r)) (< (p_start (q_period r)) (p_end (q_period r2))) (< (p_start (q_period r2)) (p_end (q_period r)))))))
(define-fun C_R50 ((r Req)) Bool (forall ((r2 Req)) (=> (and (not (= r2 r)) (= (kind r2) rent) (= (now r2) (now r)) (= (q_bike r2) (q_bike r)) (< (p_start (q_period r)) (p_end (q_period r2))) (< (p_start (q_period r2)) (p_end (q_period r)))) (and (xor (accepted r) (accepted r2)) (gives_reason (ite (accepted r) r2 r) not_available)))))
(define-fun T_R51 ((r Req)) Bool (and (= (kind r) cancel) (accepted r)))
(define-fun C_R51 ((r Req)) Bool (shows r i_status_cancelled))
(define-fun T_R52 ((r Req)) Bool (let ((a (before r)) (x (q_res r))) (and (= (kind r) cancel) (exists_in a x) (< (now r) (p_start (res_period a x))))))
(define-fun C_R52 ((r Req)) Bool (cancelled (after r) (q_res r)))
(define-fun T_R53 ((r Req)) Bool (and (= (kind r) check_availability) (complete r)))
(define-fun C_R53 ((r Req)) Bool (xor (shows r i_available) (shows r i_not_available)))
(define-fun T_R54 ((r Req)) Bool (and (= (kind r) rent) (exists ((r2 Req)) (and (= (kind r2) check_discount) (<= (now r2) (now r))))))
(define-fun C_R54 ((r Req)) Bool (let ((b (after r))) (forall ((x Res)) (=> (and (exists_in b x) (not (exists_in (before r) x))) (and (= (res_pct b x) (granted_pct r)) (= (res_amount b x) (amount r)))))))
; R54 LOST: that the discount is worked out anew, not reused
(define-fun T_R55 ((r Req)) Bool (and (or (= (kind r) rent) (= (kind r) check_discount)) (= (ctype (q_info r)) individual) (>= (counted_incidents r) 5)))
(define-fun C_R55 ((r Req)) Bool (and (qualifies r by_incidents) (= (pct r by_incidents) 10)))
(define-fun T_R56 ((r Req)) Bool (and (or (= (kind r) rent) (= (kind r) check_discount)) (= (ctype (q_info r)) business) (>= (- (p_end (q_period r)) (p_start (q_period r))) 1440)))
(define-fun C_R56 ((r Req)) Bool (and (qualifies r by_duration) (= (pct r by_duration) 15)))
'''

CODEX = r'''(define-fun T_R01 ((r Req)) Bool (let ((b (before r)) (s (q_res r))) (and (= (kind r) cancel) (exists_in b s) (not (cancelled b s)) (= (p_start (res_period b s)) (+ (now r) 1)))))
(define-fun C_R01 ((r Req)) Bool (and (exists_in (after r) (q_res r)) (cancelled (after r) (q_res r))))
(define-fun T_R02 ((r Req)) Bool (let ((b (before r)) (p (q_period r))) (and (= (kind r) check_availability) (exists ((s Res)) (and (exists_in b s) (not (cancelled b s)) (= (res_bike b s) (q_bike r)) (< (p_start p) (p_end (res_period b s))) (< (p_start (res_period b s)) (p_end p)))))))
(define-fun C_R02 ((r Req)) Bool (says_not_available r))
(define-fun T_R03 ((r Req)) Bool (and (= (kind r) rent) (accepted r)))
(define-fun C_R03 ((r Req)) Bool (shows r i_full_reservation))
(define-fun T_R04 ((r Req)) Bool (and (= (kind r) rent) (= (ctype (q_info r)) business) (>= (- (p_end (q_period r)) (p_start (q_period r))) 2880)))
(define-fun C_R04 ((r Req)) Bool (= (granted_pct r) 20))
(define-fun T_R05 ((r Req)) Bool (and (= (kind r) check_discount) (not (available (before r) (q_bike r) (q_period r)))))
(define-fun C_R05 ((r Req)) Bool (and (returns_discount r) (= (granted_pct r) 0)))
; R06 NOT TRANSLATABLE: The vocabulary cannot express API exposure or callability by other systems.
(define-fun T_R07 ((r Req)) Bool (and (or (= (kind r) rent) (= (kind r) check_discount)) (= (ctype (q_info r)) individual) (>= (weight (q_bike r)) 36.0)))
(define-fun C_R07 ((r Req)) Bool (and (qualifies r by_weight) (= (pct r by_weight) 25)))
(define-fun T_R08 ((r Req)) Bool (or (= (kind r) rent) (= (kind r) check_discount)))
(define-fun C_R08 ((r Req)) Bool (let ((d (- (* 100 (amount r)) (* (granted_pct r) (value r))))) (and (<= (- 50) d) (<= d 50))))
(define-fun T_R09 ((r Req)) Bool true)
(define-fun C_R09 ((r Req)) Bool (and (temp_obtained r) (incidents_obtained r)))
(define-fun T_R10 ((r Req)) Bool (and (or (= (kind r) rent) (= (kind r) check_discount)) (= (ctype (q_info r)) business) (>= (value r) 10000)))
(define-fun C_R10 ((r Req)) Bool (and (qualifies r by_value) (= (pct r by_value) 5)))
(define-fun T_R11 ((r Req)) Bool (and (= (kind r) cancel) (accepted r)))
(define-fun C_R11 ((r Req)) Bool (not (exists_in (after r) (q_res r))))
(define-fun T_R12 ((r Req)) Bool true)
(define-fun C_R12 ((r Req)) Bool (let ((b (before r)) (a (after r))) (forall ((s Res)) (=> (and (exists_in b s) (exists_in a s)) (and (= (res_value a s) (res_value b s)) (= (res_pct a s) (res_pct b s)) (= (res_amount a s) (res_amount b s)))))))
(define-fun T_R13 ((r Req)) Bool (or (= (kind r) rent) (= (kind r) check_discount)))
(define-fun C_R13 ((r Req)) Bool (= (counted_incidents r) (incidents_reported r 1000 12)))
(define-fun T_R14 ((r Req)) Bool (let ((b (before r))) (and (= (kind r) rent) (exists ((s Res)) (and (exists_in b s) (not (cancelled b s)) (= (res_bike b s) (q_bike r)) (= (p_start (q_period r)) (p_end (res_period b s))))))))
(define-fun C_R14 ((r Req)) Bool (and (not (accepted r)) (gives_reason r not_available)))
(define-fun T_R15 ((r Req)) Bool (and (= (kind r) cancel) (accepted r)))
(define-fun C_R15 ((r Req)) Bool (let ((b (before r)) (a (after r)) (s (q_res r))) (and (= (returned_res r) s) (forall ((f Field)) (returns r f)) (cancelled a s) (= (res_bike a s) (res_bike b s)) (= (res_info a s) (res_info b s)) (= (res_period a s) (res_period b s)) (= (res_loc a s) (res_loc b s)) (= (res_value a s) (res_value b s)) (= (res_pct a s) (res_pct b s)) (= (res_amount a s) (res_amount b s)))))
(define-fun T_R16 ((r Req)) Bool (ite (= (kind r) cancel) (not (exists_in (before r) (q_res r))) (not (bike_exists (q_bike r)))))
(define-fun C_R16 ((r Req)) Bool (and (not (accepted r)) (ite (= (kind r) cancel) (gives_reason r unknown_reservation) (gives_reason r unknown_bike))))
; R16 LOST: Individual identifier presence cannot be tested on incomplete requests.
(define-fun T_R17 ((r Req)) Bool (= (kind r) check_discount))
(define-fun C_R17 ((r Req)) Bool (returns_discount r))
(define-fun T_R18 ((r Req)) Bool (or (= (kind r) rent) (= (kind r) check_discount)))
(define-fun C_R18 ((r Req)) Bool (let ((p (q_period r))) (= (value r) (* (hourly_cents (q_bike r)) (div (+ (- (p_end p) (p_start p)) 59) 60)))))
(define-fun T_R19 ((r Req)) Bool (and (= (kind r) check_discount) (not (temp_obtained r))))
(define-fun C_R19 ((r Req)) Bool (not (accepted r)))
(define-fun T_R20 ((r Req)) Bool (and (= (kind r) cancel) (not (accepted r))))
(define-fun C_R20 ((r Req)) Bool (let ((b (before r)) (a (after r)) (s (q_res r))) (and (= (exists_in a s) (exists_in b s)) (=> (exists_in b s) (and (= (cancelled a s) (cancelled b s)) (= (res_bike a s) (res_bike b s)) (= (res_info a s) (res_info b s)) (= (res_period a s) (res_period b s)) (= (res_loc a s) (res_loc b s)) (= (res_value a s) (res_value b s)) (= (res_pct a s) (res_pct b s)) (= (res_amount a s) (res_amount b s)) (= (gives_reason r already_cancelled) (cancelled b s)) (= (gives_reason r already_started) (<= (p_start (res_period b s)) (now r))))))))
(define-fun T_R21 ((r Req)) Bool (and (= (kind r) cancel) (accepted r)))
(define-fun C_R21 ((r Req)) Bool (let ((b (before r)) (a (after r)) (s (q_res r))) (and (exists_in a s) (= (res_pct a s) (res_pct b s)) (= (res_amount a s) (res_amount b s)))))
(define-fun T_R22 ((r Req)) Bool (or (not (complete r)) (and (not (= (kind r) cancel)) (<= (p_end (q_period r)) (p_start (q_period r))))))
(define-fun C_R22 ((r Req)) Bool (and (not (accepted r)) (=> (not (complete r)) (gives_reason r missing_information)) (=> (and (not (= (kind r) cancel)) (<= (p_end (q_period r)) (p_start (q_period r)))) (gives_reason r bad_period))))
(define-fun T_R23 ((r Req)) Bool (and (or (= (kind r) rent) (= (kind r) check_discount)) (= (ctype (q_info r)) individual) (>= (weight (q_bike r)) 15.0)))
(define-fun C_R23 ((r Req)) Bool (let ((k (to_int (- (weight (q_bike r)) 15.0)))) (and (qualifies r by_weight) (= (pct r by_weight) (ite (> k 20) 20 k)))))
(define-fun T_R24 ((r Req)) Bool (and (or (= (kind r) rent) (= (kind r) check_discount)) (= (ctype (q_info r)) individual) (temp_obtained r) (< (forecast_at_start r) 10.0)))
(define-fun C_R24 ((r Req)) Bool (and (qualifies r by_temperature) (= (pct r by_temperature) 5)))
(define-fun T_R25 ((r Req)) Bool (= (kind r) check_discount))
(define-fun C_R25 ((r Req)) Bool (and (shows r i_discount_percentage) (shows r i_discount_amount)))
(define-fun T_R26 ((r Req)) Bool (and (= (kind r) check_availability) (complete r)))
(define-fun C_R26 ((r Req)) Bool (let ((v (available (before r) (q_bike r) (q_period r)))) (and (= (says_available r) v) (= (says_not_available r) (not v)))))
(define-fun T_R27 ((r Req)) Bool true)
(define-fun C_R27 ((r Req)) Bool (forall ((s Res)) (=> (exists_in (before r) s) (exists_in (after r) s))))
(define-fun T_R28 ((r Req)) Bool (and (or (= (kind r) rent) (= (kind r) check_discount)) (= (ctype (q_info r)) business) (< (- (p_end (q_period r)) (p_start (q_period r))) 2880)))
(define-fun C_R28 ((r Req)) Bool (and (= (granted_pct r) 0) (= (amount r) 0)))
(define-fun T_R29 ((r Req)) Bool (and (= (kind r) check_discount) (complete r)))
(define-fun C_R29 ((r Req)) Bool (returns_discount r))
(define-fun T_R30 ((r Req)) Bool (let ((b (before r)) (s (q_res r))) (and (= (kind r) cancel) (exists_in b s) (or (cancelled b s) (<= (p_start (res_period b s)) (now r))))))
(define-fun C_R30 ((r Req)) Bool (let ((b (before r)) (s (q_res r))) (and (not (accepted r)) (=> (cancelled b s) (gives_reason r already_cancelled)) (=> (<= (p_start (res_period b s)) (now r)) (gives_reason r already_started)))))
(define-fun T_R31 ((r Req)) Bool (exists ((s Res)) (and (exists_in (before r) s) (<= (p_start (res_period (before r) s)) (now r)))))
(define-fun C_R31 ((r Req)) Bool (let ((b (before r)) (a (after r))) (forall ((s Res)) (=> (and (exists_in b s) (not (cancelled b s)) (<= (p_start (res_period b s)) (now r)) (exists_in a s)) (not (cancelled a s))))))
(define-fun T_R32 ((r Req)) Bool (and (or (= (kind r) rent) (= (kind r) check_discount)) (= (ctype (q_info r)) business)))
(define-fun C_R32 ((r Req)) Bool (<= (granted_pct r) 15))
; R33 NOT TRANSLATABLE: The vocabulary cannot evaluate the same request's discount under counterfactual bike availability.
(define-fun T_R34 ((r Req)) Bool (exists ((s Res)) (and (exists_in (before r) s) (< (now r) (p_start (res_period (before r) s)) (+ (now r) 60)))))
(define-fun C_R34 ((r Req)) Bool (let ((b (before r)) (a (after r))) (forall ((s Res)) (=> (and (exists_in b s) (not (cancelled b s)) (< (now r) (p_start (res_period b s)) (+ (now r) 60)) (exists_in a s)) (not (cancelled a s))))))
(define-fun T_R35 ((r Req)) Bool (and (= (kind r) cancel) (accepted r)))
(define-fun C_R35 ((r Req)) Bool (available (after r) (res_bike (before r) (q_res r)) (res_period (before r) (q_res r))))
(define-fun T_R36 ((r Req)) Bool (not (accepted r)))
(define-fun C_R36 ((r Req)) Bool (and (shows r i_reason) (keeps_entries r)))
(define-fun T_R37 ((r Req)) Bool (and (or (= (kind r) rent) (= (kind r) check_discount)) (= (ctype (q_info r)) individual) (or (= (counted_incidents r) 3) (= (counted_incidents r) 4))))
(define-fun C_R37 ((r Req)) Bool (and (qualifies r by_incidents) (= (pct r by_incidents) 5)))
(define-fun T_R38 ((r Req)) Bool (exists ((s Res)) (and (exists_in (before r) s) (cancelled (before r) s))))
(define-fun C_R38 ((r Req)) Bool (let ((b (before r)) (a (after r))) (forall ((s Res)) (=> (and (exists_in b s) (cancelled b s)) (and (exists_in a s) (cancelled a s) (= (res_bike a s) (res_bike b s)) (= (res_info a s) (res_info b s)) (= (res_period a s) (res_period b s)) (= (res_loc a s) (res_loc b s)) (= (res_value a s) (res_value b s)) (= (res_pct a s) (res_pct b s)) (= (res_amount a s) (res_amount b s)))))))
(define-fun T_R39 ((r Req)) Bool (and (= (kind r) rent) (complete r) (available (before r) (q_bike r) (q_period r))))
(define-fun C_R39 ((r Req)) Bool (let ((a (after r)) (s (returned_res r))) (and (exists_in a s) (not (exists_in (before r) s)) (= (res_bike a s) (q_bike r)) (= (res_info a s) (q_info r)) (= (res_period a s) (q_period r)) (= (res_loc a s) (q_loc r)) (= (res_value a s) (value r)) (= (res_pct a s) (granted_pct r)) (= (res_amount a s) (amount r)) (forall ((f Field)) (returns r f)))))
(define-fun T_R40 ((r Req)) Bool (and (= (kind r) rent) (not (available (before r) (q_bike r) (q_period r)))))
(define-fun C_R40 ((r Req)) Bool (and (forall ((s Res)) (=> (exists_in (after r) s) (exists_in (before r) s))) (gives_reason r not_available)))
(define-fun T_R41 ((r Req)) Bool true)
(define-fun C_R41 ((r Req)) Bool (forall ((s Res)) (=> (and (exists_in (after r) s) (not (exists_in (before r) s))) (>= (p_start (res_period (after r) s)) (now r)))))
(define-fun T_R42 ((r Req)) Bool (or (= (kind r) rent) (= (kind r) check_discount)))
(define-fun C_R42 ((r Req)) Bool (ite (exists ((d Rule)) (qualifies r d)) (and (exists ((d Rule)) (and (qualifies r d) (= (granted_pct r) (pct r d)))) (forall ((d Rule)) (=> (qualifies r d) (>= (granted_pct r) (pct r d))))) (= (granted_pct r) 0)))
(define-fun T_R43 ((r Req)) Bool true)
(define-fun C_R43 ((r Req)) Bool (let ((a (after r))) (forall ((s Res) (t Res)) (=> (and (distinct s t) (exists_in a s) (exists_in a t) (not (cancelled a s)) (not (cancelled a t)) (= (res_bike a s) (res_bike a t))) (or (<= (p_end (res_period a s)) (p_start (res_period a t))) (<= (p_end (res_period a t)) (p_start (res_period a s))))))))
(define-fun T_R44 ((r Req)) Bool true)
(define-fun C_R44 ((r Req)) Bool (let ((a (after r))) (forall ((b Bike) (p Period)) (= (available a b p) (not (exists ((s Res)) (and (exists_in a s) (not (cancelled a s)) (= (res_bike a s) b) (< (p_start p) (p_end (res_period a s))) (< (p_start (res_period a s)) (p_end p)))))))))
(define-fun T_R45 ((r Req)) Bool (and (or (= (kind r) rent) (= (kind r) check_discount)) (or (not (temp_obtained r)) (not (incidents_obtained r)))))
(define-fun C_R45 ((r Req)) Bool (and (=> (not (temp_obtained r)) (not (qualifies r by_temperature))) (=> (not (incidents_obtained r)) (not (qualifies r by_incidents)))))
; R45 LOST: Whether the discount calculation actually ran is unobservable.
(define-fun T_R46 ((r Req)) Bool (or (= (kind r) rent) (= (kind r) check_discount)))
(define-fun C_R46 ((r Req)) Bool (forall ((s Req) (d Rule)) (=> (and (= (kind s) (ite (= (kind r) rent) check_discount rent)) (= (q_bike r) (q_bike s)) (= (q_info r) (q_info s)) (= (q_period r) (q_period s)) (= (q_loc r) (q_loc s)) (= (value r) (value s)) (= (temp_obtained r) (temp_obtained s)) (=> (temp_obtained r) (= (forecast_at_start r) (forecast_at_start s))) (= (incidents_obtained r) (incidents_obtained s)) (= (counted_incidents r) (counted_incidents s))) (and (= (qualifies r d) (qualifies s d)) (=> (qualifies r d) (= (pct r d) (pct s d)))))))
(define-fun T_R47 ((r Req)) Bool (and (or (= (kind r) rent) (= (kind r) check_discount)) (= (ctype (q_info r)) individual) (< (weight (q_bike r)) 16.0)))
(define-fun C_R47 ((r Req)) Bool (<= (granted_pct r) 10))
(define-fun T_R48 ((r Req)) Bool (exists ((s Res)) (and (exists_in (after r) s) (not (exists_in (before r) s)))))
(define-fun C_R48 ((r Req)) Bool (forall ((s Res)) (=> (and (exists_in (after r) s) (not (exists_in (before r) s))) (and (= (returned_res r) s) (forall ((f Field)) (returns r f))))))
(define-fun T_R49 ((r Req)) Bool (and (= (kind r) rent) (< (p_start (q_period r)) (now r))))
(define-fun C_R49 ((r Req)) Bool (and (not (accepted r)) (gives_reason r start_in_past)))
(define-fun T_R50 ((r Req)) Bool (and (= (kind r) rent) (exists ((s Req)) (and (distinct r s) (= (kind s) rent) (= (q_bike r) (q_bike s)) (= (now r) (now s)) (< (p_start (q_period r)) (p_end (q_period s))) (< (p_start (q_period s)) (p_end (q_period r)))))))
(define-fun C_R50 ((r Req)) Bool (forall ((s Req)) (=> (and (distinct r s) (= (kind s) rent) (= (q_bike r) (q_bike s)) (= (now r) (now s)) (< (p_start (q_period r)) (p_end (q_period s))) (< (p_start (q_period s)) (p_end (q_period r)))) (and (distinct (accepted r) (accepted s)) (ite (accepted r) (gives_reason s not_available) (gives_reason r not_available))))))
(define-fun T_R51 ((r Req)) Bool (and (= (kind r) cancel) (accepted r)))
(define-fun C_R51 ((r Req)) Bool (and (shows r i_full_reservation) (shows r i_status_cancelled)))
(define-fun T_R52 ((r Req)) Bool (let ((b (before r)) (s (q_res r))) (and (= (kind r) cancel) (exists_in b s) (< (now r) (p_start (res_period b s))))))
(define-fun C_R52 ((r Req)) Bool (and (exists_in (after r) (q_res r)) (cancelled (after r) (q_res r))))
(define-fun T_R53 ((r Req)) Bool (and (= (kind r) check_availability) (complete r)))
(define-fun C_R53 ((r Req)) Bool (or (shows r i_available) (shows r i_not_available)))
; R54 NOT TRANSLATABLE: The vocabulary cannot distinguish fresh discount computation from reuse of an earlier result.
(define-fun T_R55 ((r Req)) Bool (and (or (= (kind r) rent) (= (kind r) check_discount)) (= (ctype (q_info r)) individual) (>= (counted_incidents r) 5)))
(define-fun C_R55 ((r Req)) Bool (and (qualifies r by_incidents) (= (pct r by_incidents) 10)))
(define-fun T_R56 ((r Req)) Bool (and (or (= (kind r) rent) (= (kind r) check_discount)) (= (ctype (q_info r)) business) (>= (- (p_end (q_period r)) (p_start (q_period r))) 1440)))
(define-fun C_R56 ((r Req)) Bool (and (qualifies r by_duration) (= (pct r by_duration) 15)))'''

import z3,re,sys,random,itertools,time,json
from z3 import *
N=dict(Req=2,State=4,Bike=2,Res=3,Period=3,Loc=2,Info=2)
STATE_F=['exists_in','cancelled','res_bike','res_period','res_info','res_loc','res_value','res_pct','res_amount','available']
INPUT=set('p_start p_end ctype bike_exists weight hourly_cents kind now complete q_bike q_period q_info q_loc q_res temp_obtained forecast_at_start incidents_obtained incidents_reported before after'.split())
class World:
    def __init__(s): s.c={}; s.ax=[]; s.decl={}; s.memo={}
    def n(s,sort):
        if sort.kind()==Z3_UNINTERPRETED_SORT: return N[sort.name()]
        if sort.kind()==Z3_DATATYPE_SORT: return sort.num_constructors()
        return None
    def const(s,name,key,rng):
        k=(name,)+key
        if k in s.c: return s.c[k]
        nm=name+'_'+'_'.join(map(str,key)); n=s.n(rng)
        if name=='before': v=IntVal(2*key[0])
        elif name=='after': v=IntVal(2*key[0]+1)
        elif n is not None:
            v=Int(nm); s.ax.append(And(v>=0,v<n))
        else: v=Const(nm,rng)
        s.c[k]=v; return v
    def is_input(s,k):
        if k[0] in INPUT: return True
        return k[0] in STATE_F and k[1] in(0,2)
    def ev(s,e,env):
        if is_var(e): return env[len(env)-1-get_var_index(e)]
        key=(e.get_id(),tuple(env)); 
        if key in s.memo: return s.memo[key][0]
        r=s._ev(e,env); s.memo[key]=(r,e); return r
    def fin(s,v,n):  # finite value -> list of (idx,guard)
        if isinstance(v,int): return [(v,None)]
        v=simplify(v)
        if is_int_value(v): return [(v.as_long(),None)]
        return [(i,v==i) for i in range(n)]
    def _ev(s,e,env):
        if is_quantifier(e):
            k=e.num_vars(); doms=[range(s.n(e.var_sort(i))) for i in range(k)]
            out=[s.ev(e.body(),env+tuple(c)) for c in itertools.product(*doms)]
            return And(out) if e.is_forall() else Or(out)
        d=e.decl(); kd=d.kind(); ch=e.children()
        if kd==Z3_OP_UNINTERPRETED:
            if d.arity()==0: return env0[d.name()]
            opts=[]
            for a in ch:
                n=s.n(a.sort()); v=s.ev(a,env)
                opts.append(s.fin(v,n) if n is not None else [(simplify(v).as_long(),None)])
            res=None; rng=d.range()
            for combo in itertools.product(*opts):
                c=s.const(d.name(),tuple(i for i,_ in combo),rng); g=[x for _,x in combo if x is not None]
                res=c if (res is None or not g) else If(And(g),c,res)
            return res
        if kd==Z3_OP_DT_CONSTRUCTOR:
            so=e.sort(); return [so.constructor(i).name() for i in range(so.num_constructors())].index(d.name())
        if kd==Z3_OP_DT_IS or kd==Z3_OP_DT_RECOGNISER:
            so=ch[0].sort(); i=[so.recognizer(i).name() for i in range(so.num_constructors())].index(d.name()) if kd==Z3_OP_DT_RECOGNISER else [so.constructor(j).name() for j in range(so.num_constructors())].index(d.params()[0].name())
            return s.w(s.ev(ch[0],env))==i
        vs=[s.ev(c,env) for c in ch]
        if kd in(Z3_OP_EQ,Z3_OP_DISTINCT):
            so=ch[0].sort()
            if so.kind()==Z3_UNINTERPRETED_SORT and so.name()=='State':
                eq=lambda a,b:Or([And([x for x in(g,h) if x is not None]+[s.same(i,j)]) for i,g in s.fin(a,4) for j,h in s.fin(b,4)])
            else: eq=lambda a,b:s.w(a)==s.w(b)
            if kd==Z3_OP_EQ: return eq(*vs)
            return And([Not(eq(a,b)) for a,b in itertools.combinations(vs,2)])
        vs=[s.w(v) for v in vs]
        if kd==Z3_OP_AND: return And(vs)
        if kd==Z3_OP_OR: return Or(vs)
        if kd==Z3_OP_ITE: return If(*vs)
        if not vs: return e
        if kd==Z3_OP_ADD: return Sum(vs) if len(vs)>1 else vs[0]
        if kd==Z3_OP_MUL: return Product(vs)
        return d(*vs)
    def w(s,v): return IntVal(v) if isinstance(v,int) else v
    def same(s,i,j):
        if i==j: return BoolVal(True)
        out=[]
        for f in STATE_F:
            dc=DECL[f]
            for key in itertools.product(*[range(s.n(dc.domain(a))) for a in range(1,dc.arity())]):
                out.append(s.const(f,(i,)+key,dc.range())==s.const(f,(j,)+key,dc.range()))
        return And(out)
DECL={}
def base_decls():
    names=re.findall(r'\(declare-fun (\w+) \(',VOC)
    sv=Solver(); 
    # get decls through dummy assertions
    for nm in names:
        m=re.search(r'\(declare-fun '+nm+r' \(([^)]*)\) (\w+)\)',VOC); args=m[1].split()
        q=' '.join(f'(declare-const x{i} {a})' for i,a in enumerate(args))
        a=parse_smt2_string(VOC+q+f'(assert (= ({nm} {" ".join("x%d"%i for i in range(len(args)))}) ({nm} {" ".join("x%d"%i for i in range(len(args)))})))')[0]
        DECL[nm]=a.arg(0).decl()
env0={'r0':0}
def load(text):
    """-> {R: (T,C)} parsed, errors, notes"""
    defs={};notes={};err={}
    for l in text.splitlines():
        m=re.match(r'\s*\(define-fun ([TC])_(R\d\d) ',l)
        if m: defs.setdefault(m[2],{})[m[1]]=l
        m=re.match(r'\s*;\s*(R\d\d) (NOT TRANSLATABLE|LOST):? ?(.*)',l)
        if m: notes.setdefault(m[1],[]).append((m[2],m[3]))
    out={}
    for r,d in sorted(defs.items()):
        try:
            a=parse_smt2_string(VOC+d['T']+d['C']+f'(declare-const r0 Req)(declare-const zT Bool)(declare-const zC Bool)(assert (= zT (T_{r} r0)))(assert (= zC (C_{r} r0)))')
            out[r]=(a[0].arg(1),a[1].arg(1))
        except Exception as x: err[r]=str(x)[:200]
    return out,notes,err
def wf(w):
    c=lambda n,*k:w.const(n,k,DECL[n].range()); A=[]
    for p in range(N['Period']):
        for q in range(p): A.append(Or(c('p_start',p)!=c('p_start',q),c('p_end',p)!=c('p_end',q)))
    for b in range(N['Bike']): A+=[c('weight',b)>0,c('hourly_cents',b)>0]
    for r in range(N['Req']): A+=[c('counted_incidents',r)>=0]
    A+=[v>=0 for k,v in list(w.c.items()) if k[0]=='incidents_reported']
    return A
def avail(w,s,b,p):
    c=lambda n,*k:w.const(n,k,DECL[n].range())
    ov=[And(c('exists_in',s,x),Not(c('cancelled',s,x)),c('res_bike',s,x)==b,c('res_period',s,x)==q,c('p_start',q)<c('p_end',p),c('p_start',p)<c('p_end',q)) for x in range(N['Res']) for q in range(N['Period'])]
    return Not(Or(ov))
def lawful(w,s):
    c=lambda n,*k:w.const(n,k,DECL[n].range()); A=[]
    R=range(N['Res']);P=range(N['Period'])
    for x in R:
        A.append(Implies(c('exists_in',s,x),And([Implies(c('res_period',s,x)==p,c('p_start',p)<c('p_end',p)) for p in P]+[Implies(c('res_bike',s,x)==b,c('bike_exists',b)) for b in range(N['Bike'])])))
        A.append(And(c('res_pct',s,x)>=0,c('res_pct',s,x)<=20,c('res_value',s,x)>0,c('res_amount',s,x)>=0))
        for y in range(x):
            A.append(Not(And(c('exists_in',s,x),c('exists_in',s,y),Not(c('cancelled',s,x)),Not(c('cancelled',s,y)),c('res_bike',s,x)==c('res_bike',s,y),Or([And(c('res_period',s,x)==p,c('res_period',s,y)==q,c('p_start',p)<c('p_end',q),c('p_start',q)<c('p_end',p)) for p in P for q in P]))))
    for b in range(N['Bike']):
        for p in P: A.append(c('available',s,b,p)==avail(w,s,b,p))
    return A
base_decls()
import os
LINK=os.environ.get('LINK')=='1'
MAP=dict(x.split('=') for x in MAPTEXT.split())
def prep(files):
    w=World(); S={}
    for tag,f in files.items():
        o,n,e=load(f); S[tag]=dict(o=o,n=n,e=e,F={r:(w.w(w.ev(T,())),w.w(w.ev(C,()))) for r,(T,C) in o.items()})
    # a second request, for rules over two requests: evaluate every rule for r1 too
    env0['r0']=1; w.memo.clear()
    for tag in S: S[tag]['G']={r:(w.w(w.ev(T,())),w.w(w.ev(C,()))) for r,(T,C) in S[tag]['o'].items()}
    env0['r0']=0
    base=wf(w)+lawful(w,0)+lawful(w,2)
    c=lambda n,*k:w.const(n,k,DECL[n].range())
    for st in(0,2): base.append(Not(c('exists_in',st,2)))   # room for one more reservation
    if LINK:   # added after the first look: a refused request does nothing and answers nothing but a reason
        for r in(0,1):
            a,b=2*r,2*r+1
            base.append(Implies(Not(c('accepted',r)),And([w.same(a,b),Not(c('says_available',r)),Not(c('says_not_available',r)),Not(c('returns_discount',r)),Not(c('shows',r,0)),Not(c('shows',r,1))]+[Not(c('shows',r,i)) for i in(2,3,4,5)]+[Not(c('returns',r,i)) for i in range(8)])))
    base+=w.ax
    return w,S,base
def agree(w,S,base,a='claude',b='codex'):
    res={}
    for r in sorted(MAP):
        A,B=S[a]['F'].get(r),S[b]['F'].get(r)
        if A is None or B is None: res[r]='-'; continue
        q=[]
        for X,Y in((A,B),(B,A)):
            s=Solver(); s.set('timeout',20000); s.add(base); s.add(Implies(*X)); s.add(Not(Implies(*Y))); q.append(s.check())
        # q0: a holds, b broken possible -> b says more
        res[r]={('unsat','unsat'):'same',('sat','unsat'):f'{b} says more',('unsat','sat'):f'{a} says more',('sat','sat'):'both differ'}.get((str(q[0]),str(q[1])),f'unknown {q}')
    return res
def reach(w,S,base,tag):
    out={}
    for r,(T,C) in S[tag]['F'].items():
        s=Solver(); s.set('timeout',20000); s.add(base); s.add(T); out[r]=str(s.check())
    return out
def atoms_of(w,exprs):
    inp={v.get_id() for k,v in w.c.items() if w.is_input(k) and not is_int_value(v)}; seen={}; res={}
    def f(e):
        if e.get_id() in seen: return seen[e.get_id()]
        if is_const(e): r=(e.get_id() in inp) or e.decl().kind()!=Z3_OP_UNINTERPRETED
        else:
            r=all([f(c) for c in e.children()])
        seen[e.get_id()]=r
        if r and is_bool(e) and not is_true(e) and not is_false(e) and e.decl().kind() not in(Z3_OP_AND,Z3_OP_OR,Z3_OP_NOT,Z3_OP_IMPLIES,Z3_OP_ITE): res[e.get_id()]=e
        return r
    for e in exprs: f(e)
    return list(res.values())
def conflicts(w,S,base,tag,rules,hard=None,secs=60,seed=1,single=True,must=None):
    """look for lawful inputs for which no answer satisfies the rules; returns {smallest set: example}"""
    rnd=random.Random(seed); F,G=S[tag]['F'],S[tag]['G']
    sel={r:Bool('sel_'+r) for r in rules}
    out=Solver(); out.set('timeout',10000); out.add(base)
    for r in rules: out.add(Implies(sel[r],And(Implies(*F[r]),Implies(*G[r]))))
    ins=Solver(); ins.add(base)
    I=[v for k,v in w.c.items() if w.is_input(k) and not is_int_value(v)]
    ats=atoms_of(w,[simplify(x) for r in rules for x in F[r]]+[x for r in rules for x in F[r]])
    trig=[F[r][0] for r in rules]; found={}; n=0; unk=0; t0=time.time()
    kindv=w.c[('kind',0)]; k1=w.c.get(('kind',1))
    goals=[[a] for a in trig]+[[a,b] for a,b in itertools.combinations(trig,2)]; rnd.shuffle(goals)
    if must: goals=[[F[must][0]]]*20+[[F[must][0],b] for b in trig]*2
    quiet=[] 
    if single and k1 is not None:  # the second request is a check that does not matter
        quiet=[k1==0]
    gi=0
    while time.time()-t0<secs:
        ins.push(); ins.add(quiet)
        if gi<len(goals): 
            ins.add(goals[gi]); gi+=1
        else: ins.add(kindv==rnd.randrange(4))
        if ins.check()!=sat: ins.pop(); continue
        for a in rnd.sample(ats,min(10,len(ats))):
            ins.push(); ins.add(a if rnd.random()<.5 else Not(a))
            if ins.check()!=sat: ins.pop(); 
        ins.check(); m=ins.model(); fix=[v==m.eval(v,model_completion=True) for v in I]
        while ins.num_scopes(): ins.pop()
        n+=1; out.push(); out.add(fix)
        mp=Solver(); 
        lim=0
        while lim<25 and mp.check()==sat:
            lim+=1; mm=mp.model(); seedset=[r for r in rules if not is_false(mm.eval(sel[r]))]
            c=out.check([sel[r] for r in seedset])
            if c==unknown: unk+=1; break
            if c==sat:
                mo=out.model(); grow=[r for r in seedset]
                for r in rules:
                    if r not in grow and out.check([sel[x] for x in grow+[r]])==sat: grow.append(r)
                rest=[sel[r] for r in rules if r not in grow]
                if not rest: break
                mp.add(Or(rest))
            else:
                core=[r for r in seedset if any(sel[r].eq(x) for x in out.unsat_core())]
                for r in list(core):
                    t=[x for x in core if x!=r]
                    if out.check([sel[x] for x in t])==unsat: core=t
                key=tuple(sorted(core)); 
                if key not in found: found[key]=m
                mp.add(Or([Not(sel[r]) for r in core]))
        out.pop()
    return found,dict(inputs=n,unknown=unk,pairs_done=min(gi,len(goals)),pairs=len(goals))
def show(w,m,r=0):
    g=lambda n,*k:m.eval(w.c[(n,)+k],model_completion=True) if (n,)+k in w.c else '?'
    kd='check rent cancel discount'.split(); i=lambda v:v.as_long()
    p=i(g('q_period',r)) if ('q_period',r) in w.c else 0; b=i(g('q_bike',r)) if ('q_bike',r) in w.c else 0; x=i(g('q_res',r)) if ('q_res',r) in w.c else 0
    s=f"{kd[i(g('kind',r))]} now={g('now',r)} period={g('p_start',p)}..{g('p_end',p)} bike_exists={g('bike_exists',b)} avail={g('available',2*r,b,p)} complete={g('complete',r)} temp={g('temp_obtained',r)} inc={g('incidents_obtained',r)}"
    if i(g('kind',r))==2: q=i(g('res_period',2*r,x)); s+=f" res: exists={g('exists_in',2*r,x)} cancelled={g('cancelled',2*r,x)} {g('p_start',q)}..{g('p_end',q)}"
    return s

if __name__ == '__main__':
    import collections
    secs=int(sys.argv[1]) if len(sys.argv)>1 else 20
    w,S,B=prep(dict(claude=CLAUDE,codex=CODEX)); a=agree(w,S,B)
    print('same meaning, the 44:',collections.Counter(v for r,v in a.items() if MAP[r][0]!='N'))
    print({MAP[r]:v for r,v in a.items() if v!='same'})
    inv={v:k for k,v in MAP.items()}
    for tag in S:
        print(tag,'triggers that cannot occur:',[MAP[r] for r,v in reach(w,S,B,tag).items() if v!='sat'])
        base=[r for r in S[tag]['F'] if MAP[r][0]!='N']
        for single in (True,False):
            f,st=conflicts(w,S,B,tag,base,secs=secs,seed=11,single=single)
            print(tag,'one request' if single else 'two requests',st,sorted(' + '.join(sorted(MAP[r] for r in k)) for k in f))
        base=[r for r in base if MAP[r]!='PRD-12']
        for i in range(1,13):
            r=inv[f'N{i:02d}']; f,st=conflicts(w,S,B,tag,base+[r],secs=secs,seed=i,must=r)
            print(tag,f'N{i:02d}',sorted(' + '.join(sorted(MAP[x] for x in k if x!=r)) for k in f if r in k)[:7] or 'none')
