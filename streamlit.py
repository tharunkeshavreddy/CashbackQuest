import math
import textwrap

import streamlit as st


# ------------------------------------------------------------
# Configuration
# ------------------------------------------------------------

DEFAULT_ORDER_AMOUNT = 500.00
DEFAULT_CASHBACK_PERCENT = 10.00
DEFAULT_CASHBACKS_RECEIVED = 0

MAX_ORDER_AMOUNT = 1_000_000.00
MAX_CASHBACKS_RECEIVED = 1_000_000


# ------------------------------------------------------------
# Page setup
# ------------------------------------------------------------

st.set_page_config(
    page_title="Cashback Quest",
    layout="centered",
)


# ------------------------------------------------------------
# Styling
# ------------------------------------------------------------

st.markdown(
    """
    <style>
        .stApp {
            background:
                radial-gradient(
                    circle at 10% 10%,
                    rgba(251, 191, 36, 0.22),
                    transparent 28%
                ),
                radial-gradient(
                    circle at 90% 20%,
                    rgba(52, 211, 153, 0.22),
                    transparent 30%
                ),
                radial-gradient(
                    circle at 50% 100%,
                    rgba(96, 165, 250, 0.18),
                    transparent 35%
                ),
                linear-gradient(
                    145deg,
                    #fffdf5 0%,
                    #f0fdf4 50%,
                    #eff6ff 100%
                );

            background-attachment: fixed;
        }

        .block-container {
            width: 100%;
            max-width: 900px;
            padding-top: 2rem;
            padding-bottom: 4rem;
        }

        h2,
        h3 {
            color: #172033;
            letter-spacing: -0.025em;
        }

        /* Header */

        .app-header {
            display: flex;
            width: 100%;
            max-width: 760px;
            margin: 0 auto 2rem;
            padding: 0;
            box-sizing: border-box;
            flex-direction: column;
            align-items: center;
            text-align: center;
        }

        .main-title {
            width: 100%;
            margin: 0;
            padding: 0;
            color: #172033;
            font-size: clamp(2.8rem, 7vw, 4.8rem);
            font-weight: 900;
            letter-spacing: -0.055em;
            line-height: 1.05;
            text-align: center;
        }

        .main-subtitle {
            width: 100%;
            margin: 1.2rem 0 0;
            padding: 0;
            color: #64748b;
            font-size: 1rem;
            font-weight: 500;
            line-height: 1.5;
            text-align: center;
        }

        .main-description {
            width: 100%;
            max-width: 680px;
            margin: 0.9rem auto 0;
            padding: 0;
            color: #334155;
            font-size: 1.05rem;
            font-weight: 400;
            line-height: 1.65;
            text-align: center;
        }

        /* Input card */

        .input-card-heading {
            margin-bottom: 0.35rem;
        }

        .input-card-description {
            margin: 0 0 1.25rem;
            color: #64748b;
            font-size: 0.95rem;
            line-height: 1.5;
        }

        div[data-testid="stVerticalBlockBorderWrapper"] {
            background: rgba(255, 255, 255, 0.80);
            border: 1px solid rgba(255, 255, 255, 0.90);
            border-radius: 28px;
            box-shadow: 0 24px 60px rgba(30, 41, 59, 0.09);
            backdrop-filter: blur(18px);
        }

        /* Result metrics */

        [data-testid="stMetric"] {
            min-height: 125px;
            padding: 1rem;
            background: rgba(255, 255, 255, 0.84);
            border: 1px solid rgba(148, 163, 184, 0.18);
            border-radius: 20px;
            box-shadow: 0 12px 30px rgba(30, 41, 59, 0.06);
        }

        [data-testid="stMetricLabel"] {
            color: #64748b;
            font-weight: 650;
        }

        [data-testid="stMetricValue"] {
            color: #059669;
            font-weight: 850;
        }

        /* Progress bar */

        [data-testid="stProgressBar"] > div > div {
            background: linear-gradient(
                90deg,
                #f59e0b,
                #10b981,
                #06b6d4
            );
        }

        /* Result card */

        .hero-card {
            margin: 1.25rem 0;
            padding: 1.5rem 1.7rem;
            color: white;
            background: linear-gradient(
                125deg,
                rgba(5, 150, 105, 0.96),
                rgba(13, 148, 136, 0.93)
            );
            border-radius: 26px;
            box-shadow: 0 20px 45px rgba(5, 150, 105, 0.20);
        }

        .hero-card .eyebrow {
            margin: 0 0 0.3rem;
            color: rgba(255, 255, 255, 0.78);
            font-size: 0.82rem;
            font-weight: 800;
            letter-spacing: 0.12em;
            text-transform: uppercase;
        }

        .hero-card h2 {
            margin: 0;
            color: white;
            font-size: 1.75rem;
            line-height: 1.25;
        }

        .hero-card p {
            margin: 0.6rem 0 0;
            color: rgba(255, 255, 255, 0.92);
            font-size: 1rem;
        }

        /* Progress state cards */

        .progress-state {
            margin: 0.85rem 0 1rem;
            padding: 1rem 1.1rem;
            border: 1px solid transparent;
            border-radius: 16px;
            font-size: 0.98rem;
            font-weight: 650;
            line-height: 1.5;
        }

        .progress-starting {
            color: #92400e;
            background: #fffbeb;
            border-color: #fde68a;
        }

        .progress-building {
            color: #9a3412;
            background: #fff7ed;
            border-color: #fed7aa;
        }

        .progress-halfway {
            color: #1d4ed8;
            background: #eff6ff;
            border-color: #bfdbfe;
        }

        .progress-almost {
            color: #047857;
            background: #ecfdf5;
            border-color: #a7f3d0;
        }

        .progress-complete {
            color: #166534;
            background: #f0fdf4;
            border-color: #86efac;
        }

        /* Next-order projection */

        .next-order-card {
            margin: 1rem 0;
            padding: 1.1rem 1.2rem;
            color: #0f766e;
            background: linear-gradient(
                135deg,
                rgba(204, 251, 241, 0.90),
                rgba(236, 254, 255, 0.90)
            );
            border: 1px solid rgba(20, 184, 166, 0.20);
            border-radius: 18px;
        }

        .next-order-card .projection-label {
            margin: 0 0 0.25rem;
            color: #64748b;
            font-size: 0.78rem;
            font-weight: 800;
            letter-spacing: 0.09em;
            text-transform: uppercase;
        }

        .next-order-card .projection-value {
            margin: 0;
            color: #0f766e;
            font-size: 1.05rem;
            font-weight: 800;
            line-height: 1.5;
        }

        /* Savings summary */

        .savings-summary {
            margin: 1rem 0 1.25rem;
            padding: 1.35rem;
            background: rgba(255, 255, 255, 0.84);
            border: 1px solid rgba(148, 163, 184, 0.18);
            border-radius: 22px;
            box-shadow: 0 12px 30px rgba(30, 41, 59, 0.06);
        }

        .savings-summary h3 {
            margin: 0 0 1rem;
            font-size: 1.15rem;
        }

        .summary-grid {
            display: grid;
            grid-template-columns: repeat(2, minmax(0, 1fr));
            gap: 0.8rem;
        }

        .summary-item {
            padding: 0.9rem;
            background: rgba(248, 250, 252, 0.85);
            border: 1px solid rgba(226, 232, 240, 0.85);
            border-radius: 14px;
        }

        .summary-label {
            margin: 0;
            color: #64748b;
            font-size: 0.82rem;
            font-weight: 650;
        }

        .summary-value {
            margin: 0.25rem 0 0;
            color: #172033;
            font-size: 1.08rem;
            font-weight: 850;
        }

        /* Buttons */

        .stButton > button {
            min-height: 3rem;
            color: #0f766e;
            background: rgba(255, 255, 255, 0.82);
            border: 1px solid rgba(15, 118, 110, 0.28);
            border-radius: 15px;
            font-weight: 800;
            transition:
                transform 0.15s ease,
                box-shadow 0.15s ease;
        }

        .stButton > button:hover {
            transform: translateY(-2px);
            box-shadow: 0 10px 24px rgba(5, 150, 105, 0.18);
        }

        /* Mobile layout */

        @media (max-width: 640px) {
            .block-container {
                padding-top: 1.5rem;
                padding-right: 1rem;
                padding-left: 1rem;
            }

            .app-header {
                max-width: 100%;
                margin-bottom: 1.5rem;
                padding: 0 0.25rem;
            }

            .main-title {
                font-size: clamp(2.4rem, 13vw, 3.4rem);
            }

            .main-subtitle {
                margin-top: 1rem;
                font-size: 0.92rem;
            }

            .main-description {
                margin-top: 0.8rem;
                font-size: 1rem;
                line-height: 1.55;
            }

            .hero-card {
                padding: 1.25rem;
            }

            .summary-grid {
                grid-template-columns: 1fr;
            }
        }
    </style>
    """,
    unsafe_allow_html=True,
)


# ------------------------------------------------------------
# Helper functions
# ------------------------------------------------------------

def money(value: float) -> str:
    """Format a number as Indian rupees."""
    return f"₹{value:,.2f}"


def reset_app() -> None:
    """Restore the original input values and celebration state."""
    st.session_state["order_amount"] = DEFAULT_ORDER_AMOUNT
    st.session_state["cashback_percent"] = DEFAULT_CASHBACK_PERCENT
    st.session_state["cashbacks_received"] = DEFAULT_CASHBACKS_RECEIVED
    st.session_state.pop("celebrated_result", None)


def milestone_message(progress_percent: float) -> str:
    """Return a message based on the current progress."""
    if progress_percent >= 100:
        return "Unlocked! Your cashback has officially done its job. 🎉"

    if progress_percent >= 75:
        return "You're in the final stretch. The free order is very close. 🔥"

    if progress_percent >= 50:
        return "More than halfway there. Past-you is paying future-you. 😎"

    if progress_percent >= 25:
        return "Good start. Your cashback pile is getting serious. 💪"

    if progress_percent > 0:
        return "The cashback snowball has started rolling. 🌱"

    return "Your journey starts with the next eligible order. 🚀"


def progress_state_class(progress_percent: float) -> str:
    """Return a CSS class for the current progress milestone."""
    if progress_percent >= 100:
        return "progress-complete"

    if progress_percent >= 75:
        return "progress-almost"

    if progress_percent >= 50:
        return "progress-halfway"

    if progress_percent >= 25:
        return "progress-building"

    return "progress-starting"


def create_journey(
    total_orders: int,
    completed_orders: int,
) -> str:
    """Create a visual cashback journey using emojis."""
    largest_value = max(total_orders, completed_orders, 1)
    visible_steps = min(largest_value, 30)

    tracker = []

    for order_number in range(1, visible_steps + 1):
        if order_number == total_orders:
            if completed_orders >= total_orders:
                tracker.append("🎉")
            else:
                tracker.append("🎁")

        elif order_number <= completed_orders:
            tracker.append("✅")

        elif order_number == completed_orders + 1:
            tracker.append("🟡")

        else:
            tracker.append("⚪")

    if largest_value > 30:
        tracker.append("➕")

    return " ".join(tracker)


def result_identifier(result: dict) -> tuple:
    """Identify one unique calculation result."""
    return (
        result["order_amount"],
        result["cashback_percent"],
        result["cashbacks_received"],
    )


def calculate_cashback_result(
    order_amount: float,
    cashback_percent: float,
    cashbacks_received: int,
) -> dict:
    """Calculate the cashback journey and savings information."""
    cashback_per_order = round(
        order_amount * cashback_percent / 100,
        2,
    )

    total_orders_needed = math.ceil(
        order_amount / cashback_per_order
    )

    earned_so_far = round(
        cashbacks_received * cashback_per_order,
        2,
    )

    remaining_amount = max(
        round(order_amount - earned_so_far, 2),
        0,
    )

    remaining_orders = max(
        total_orders_needed - cashbacks_received,
        0,
    )

    raw_progress_percent = (
        earned_so_far / order_amount
    ) * 100

    displayed_progress_percent = min(
        max(raw_progress_percent, 0),
        100,
    )

    extra_cashback = max(
        round(earned_so_far - order_amount, 2),
        0,
    )

    total_spent = round(
        cashbacks_received * order_amount,
        2,
    )

    net_spent = max(
        round(total_spent - earned_so_far, 2),
        0,
    )

    effective_discount = (
        earned_so_far / total_spent * 100
        if total_spent > 0
        else 0
    )

    cashback_after_next_order = round(
        earned_so_far + cashback_per_order,
        2,
    )

    progress_after_next_order = min(
        cashback_after_next_order / order_amount * 100,
        100,
    )

    remaining_orders_after_next = max(
        remaining_orders - 1,
        0,
    )

    return {
        "order_amount": order_amount,
        "cashback_percent": cashback_percent,
        "cashback_per_order": cashback_per_order,
        "cashbacks_received": cashbacks_received,
        "total_orders_needed": total_orders_needed,
        "earned_so_far": earned_so_far,
        "remaining_amount": remaining_amount,
        "remaining_orders": remaining_orders,
        "raw_progress_percent": raw_progress_percent,
        "displayed_progress_percent": displayed_progress_percent,
        "extra_cashback": extra_cashback,
        "total_spent": total_spent,
        "net_spent": net_spent,
        "effective_discount": effective_discount,
        "cashback_after_next_order": cashback_after_next_order,
        "progress_after_next_order": progress_after_next_order,
        "remaining_orders_after_next": remaining_orders_after_next,
    }


# ------------------------------------------------------------
# Header
# ------------------------------------------------------------

header_html = textwrap.dedent(
    """
    <div class="app-header">
        <div class="main-title">Cashback Quest</div>
        <div class="main-subtitle">
            Turning small cashback rewards into a future free meal.
        </div>
        <div class="main-description">
            Enter what you usually spend and your cashback rate.<br>
            Your results will update automatically as you change the values.
        </div>
    </div>
    """
).strip()

st.markdown(
    header_html,
    unsafe_allow_html=True,
)


# ------------------------------------------------------------
# Input section
# ------------------------------------------------------------

with st.container(border=True):
    st.subheader(
        "The three things I need",
        anchor=False,
    )

    st.markdown(
        """
        <p class="input-card-description">
            Change any value below and your cashback journey will
            recalculate instantly.
        </p>
        """,
        unsafe_allow_html=True,
    )

    left_column, right_column = st.columns(2)

    with left_column:
        order_amount_input = st.number_input(
            "What does one order usually cost?",
            min_value=0.01,
            max_value=MAX_ORDER_AMOUNT,
            value=DEFAULT_ORDER_AMOUNT,
            step=50.00,
            format="%.2f",
            key="order_amount",
            help=(
                "Use the value of the future order that you want your "
                "cashback to pay for. The maximum supported value is "
                f"{money(MAX_ORDER_AMOUNT)}."
            ),
        )

    with right_column:
        cashback_percent_input = st.number_input(
            "How much cashback do you get?",
            min_value=0.01,
            max_value=100.00,
            value=DEFAULT_CASHBACK_PERCENT,
            step=0.50,
            format="%.2f",
            key="cashback_percent",
            help="Enter the percentage earned on each eligible order.",
        )

    cashbacks_received_input = st.number_input(
        "How many cashbacks have you received already?",
        min_value=0,
        max_value=MAX_CASHBACKS_RECEIVED,
        value=DEFAULT_CASHBACKS_RECEIVED,
        step=1,
        key="cashbacks_received",
        help=(
            "This is usually the number of eligible orders you have "
            "completed so far."
        ),
    )


# ------------------------------------------------------------
# Reset button
# ------------------------------------------------------------

st.button(
    "Start over ↺",
    on_click=reset_app,
    use_container_width=True,
    help="Restore the original input values.",
)


# ------------------------------------------------------------
# Automatic calculation
# ------------------------------------------------------------

entered_order_amount = float(order_amount_input)
entered_cashback_percent = float(cashback_percent_input)
entered_cashbacks_received = int(cashbacks_received_input)

cashback_per_order_check = round(
    entered_order_amount
    * entered_cashback_percent
    / 100,
    2,
)

if cashback_per_order_check <= 0:
    st.error(
        "That cashback amount rounds down to zero. "
        "Try a larger order amount or cashback rate."
    )

else:
    result = calculate_cashback_result(
        order_amount=entered_order_amount,
        cashback_percent=entered_cashback_percent,
        cashbacks_received=entered_cashbacks_received,
    )

    target_unlocked = result["remaining_orders"] == 0

    # --------------------------------------------------------
    # Result hero
    # --------------------------------------------------------

    if target_unlocked:
        hero_title = "Your next order is basically free! 🎉"

        hero_text = (
            f"You've collected {money(result['earned_so_far'])} in "
            f"cashback, enough to cover an order worth "
            f"{money(result['order_amount'])}."
        )

        current_result_id = result_identifier(result)

        if (
            st.session_state.get("celebrated_result")
            != current_result_id
        ):
            st.balloons()
            st.session_state["celebrated_result"] = current_result_id

    else:
        order_word = (
            "order"
            if result["remaining_orders"] == 1
            else "orders"
        )

        hero_title = (
            f"🚀 Only {result['remaining_orders']} more "
            f"{order_word} to go!"
        )

        hero_text = (
            "Keep going at the same rate and your cashback should cover "
            f"the next {money(result['order_amount'])} order."
        )

    hero_html = textwrap.dedent(
        f"""
        <div class="hero-card">
            <p class="eyebrow">The verdict</p>
            <h2>{hero_title}</h2>
            <p>{hero_text}</p>
        </div>
        """
    ).strip()

    st.markdown(
        hero_html,
        unsafe_allow_html=True,
    )

    # --------------------------------------------------------
    # Primary metrics
    # --------------------------------------------------------

    first_metric, second_metric = st.columns(2)
    third_metric, fourth_metric = st.columns(2)

    first_metric.metric(
        "Cashback rate",
        f"{result['cashback_percent']:.2f}%",
    )

    second_metric.metric(
        "Earned each time",
        money(result["cashback_per_order"]),
    )

    third_metric.metric(
        "Money earned back",
        money(result["earned_so_far"]),
    )

    if target_unlocked:
        fourth_metric.metric(
            "Extra cashback",
            money(result["extra_cashback"]),
        )
    else:
        fourth_metric.metric(
            "Still needed",
            money(result["remaining_amount"]),
        )

    # --------------------------------------------------------
    # Progress bar and progress color state
    # --------------------------------------------------------

    st.subheader(
        "🎯 Progress to Free Food",
        anchor=False,
    )

    visible_progress = (
        result["displayed_progress_percent"] / 100
    )

    st.progress(
        visible_progress,
        text=(
            f"{result['displayed_progress_percent']:.1f}% complete"
        ),
    )

    current_progress_class = progress_state_class(
        result["raw_progress_percent"]
    )

    progress_message_html = textwrap.dedent(
        f"""
        <div class="progress-state {current_progress_class}">
            {milestone_message(result["raw_progress_percent"])}
        </div>
        """
    ).strip()

    st.markdown(
        progress_message_html,
        unsafe_allow_html=True,
    )

    # --------------------------------------------------------
    # Projection after the next order
    # --------------------------------------------------------

    if target_unlocked:
        next_order_message = (
            f"Your goal is already unlocked. One more eligible order "
            f"would increase your cashback balance to "
            f"{money(result['cashback_after_next_order'])}."
        )

    elif result["remaining_orders_after_next"] == 0:
        next_order_message = (
            f"One more eligible order should unlock your target. "
            f"You would have approximately "
            f"{money(result['cashback_after_next_order'])} in cashback."
        )

    else:
        next_order_word = (
            "order"
            if result["remaining_orders_after_next"] == 1
            else "orders"
        )

        next_order_message = (
            f"After your next eligible order, you would be approximately "
            f"{result['progress_after_next_order']:.1f}% complete, with "
            f"{result['remaining_orders_after_next']} more "
            f"{next_order_word} left."
        )

    next_order_html = textwrap.dedent(
        f"""
        <div class="next-order-card">
            <p class="projection-label">After your next order</p>
            <p class="projection-value">{next_order_message}</p>
        </div>
        """
    ).strip()

    st.markdown(
        next_order_html,
        unsafe_allow_html=True,
    )

    # --------------------------------------------------------
    # Estimated savings summary
    # --------------------------------------------------------

    st.subheader(
        "💰 Estimated Savings Summary",
        anchor=False,
    )

    if result["cashbacks_received"] == 0:
        savings_note = (
            "Complete your first eligible order to start building "
            "your savings summary."
        )

        st.info(savings_note)

    else:
        summary_html = textwrap.dedent(
            f"""
            <div class="savings-summary">
                <h3>Your cashback impact so far</h3>
                <div class="summary-grid">
                    <div class="summary-item">
                        <p class="summary-label">Estimated total spent</p>
                        <p class="summary-value">
                            {money(result["total_spent"])}
                        </p>
                    </div>
                    <div class="summary-item">
                        <p class="summary-label">Cashback earned</p>
                        <p class="summary-value">
                            {money(result["earned_so_far"])}
                        </p>
                    </div>
                    <div class="summary-item">
                        <p class="summary-label">
                            Effective spending after cashback
                        </p>
                        <p class="summary-value">
                            {money(result["net_spent"])}
                        </p>
                    </div>
                    <div class="summary-item">
                        <p class="summary-label">
                            Effective discount received
                        </p>
                        <p class="summary-value">
                            {result["effective_discount"]:.2f}%
                        </p>
                    </div>
                </div>
            </div>
            """
        ).strip()

        st.markdown(
            summary_html,
            unsafe_allow_html=True,
        )

        st.caption(
            "The estimated total spent assumes every completed order "
            "had the same value as the order amount entered above."
        )

    # --------------------------------------------------------
    # Cashback journey
    # --------------------------------------------------------

    st.subheader(
        "🚶‍➡️ Cashback Journey",
        anchor=False,
    )

    tracker = create_journey(
        result["total_orders_needed"],
        result["cashbacks_received"],
    )

    st.markdown(f"### {tracker}")

    if (
        result["cashbacks_received"]
        >= result["total_orders_needed"]
    ):
        additional_orders = (
            result["cashbacks_received"]
            - result["total_orders_needed"]
        )

        if additional_orders == 0:
            order_word = (
                "order"
                if result["total_orders_needed"] == 1
                else "orders"
            )

            st.caption(
                f"📍 You completed all "
                f"{result['total_orders_needed']} {order_word} "
                "needed to unlock your free order."
            )

        else:
            additional_word = (
                "order"
                if additional_orders == 1
                else "orders"
            )

            st.caption(
                f"📍 You reached your target after "
                f"{result['total_orders_needed']} orders and completed "
                f"{additional_orders} additional {additional_word}."
            )

    else:
        st.caption(
            f"📍 You completed "
            f"{result['cashbacks_received']} out of "
            f"{result['total_orders_needed']} orders needed "
            "for your free order."
        )

    if max(
        result["total_orders_needed"],
        result["cashbacks_received"],
    ) > 30:
        st.caption(
            "➕ Only the first 30 stops are shown to keep the journey "
            "tidy. The calculation still includes every order."
        )

    # --------------------------------------------------------
    # Calculation explanation
    # --------------------------------------------------------

    with st.expander("Wait, how did you calculate this?"):
        st.write(
            f"Each {money(result['order_amount'])} order earns about "
            f"{money(result['cashback_per_order'])} at a "
            f"{result['cashback_percent']:.2f}% cashback rate."
        )

        required_order_word = (
            "order"
            if result["total_orders_needed"] == 1
            else "orders"
        )

        st.write(
            f"You need approximately "
            f"{result['total_orders_needed']} cashback-eligible "
            f"{required_order_word} to earn enough cashback for "
            "another order of the same value."
        )

        if result["cashbacks_received"] > 0:
            st.write(
                f"Your estimated spending so far is "
                f"{money(result['total_spent'])}. After subtracting "
                f"{money(result['earned_so_far'])} in cashback, your "
                f"effective spending is approximately "
                f"{money(result['net_spent'])}."
            )

        st.caption(
            "This assumes that every order costs the same, the cashback "
            "rate stays unchanged, the rewards do not expire, and there "
            "is no cashback cap or redemption restriction."
        )


# ------------------------------------------------------------
# Footer
# ------------------------------------------------------------

st.divider()

st.caption(
    "Built during a random moment of curiosity when someone wondered "
    "'how many more orders until the cashback gods reward me?' 😄"
)