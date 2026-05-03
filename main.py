from manim import *
from manim.utils.color.XKCD import PINKISHPURPLE
import numpy as np


class GreensTheoremProof(ThreeDScene):
    def construct(self):
        # Colors from style reference
        cg = [BLUE, RED, PINKISHPURPLE]

        # ── 1. Title  (~3 s) ─────────────────────────────────────
        title = MathTex(
            r"\mathbb{G}\text{reen's } \mathbb{T}\text{heorem}",
            font_size=60,
        ).set_color_by_gradient(*cg)
        sub = Text("A Detailed Proof", font_size=28, color=GREY_B)
        sub.next_to(title, DOWN, buff=0.3)

        self.play(Write(title))
        self.play(FadeIn(sub, shift=UP * 0.3), run_time=0.5)
        self.wait(0.5)
        self.play(
            title.animate.to_edge(UP, buff=0.2).scale(0.65),
            FadeOut(sub),
        )
        self.play(FadeOut(title), run_time=0.5)

        # ── 2. Theorem Statement  (~5 s) ─────────────────────────
        label = Text("Theorem:", font_size=30, color=YELLOW)
        label.to_edge(UP, buff=0.6)

        hyp = VGroup(
            Text(
                "Let C be the positively oriented boundary of",
                font_size=22,
            ),
            Text(
                "a simply connected region D in the plane.",
                font_size=22,
            ),
        ).arrange(DOWN, buff=0.15)
        hyp.next_to(label, DOWN, buff=0.25)

        eq = MathTex(
            r"\oint_C (P\,dx + Q\,dy)"
            r" = \iint_D \left("
            r"\frac{\partial Q}{\partial x}"
            r" - \frac{\partial P}{\partial y}"
            r"\right) dA",
            font_size=36,
        ).set_color_by_gradient(*cg)
        eq.next_to(hyp, DOWN, buff=0.4)

        self.play(Write(label), run_time=0.5)
        self.play(FadeIn(hyp, shift=UP * 0.2), run_time=0.5)
        self.play(Write(eq))
        self.wait(1.5)
        self.play(FadeOut(label), FadeOut(hyp), FadeOut(eq), run_time=0.5)

        # ── 3. Strategy  (~4.5 s) ────────────────────────────────
        strat_title = Text("Proof Strategy", font_size=32, color=YELLOW)
        strat_title.to_edge(UP, buff=0.8)

        items = VGroup(
            MathTex(r"\text{Prove separately:}", font_size=26),
            MathTex(
                r"\textbf{(I)}\;\oint_C P\,dx"
                r" = -\iint_D \frac{\partial P}{\partial y}\,dA",
                font_size=28, color=BLUE,
            ),
            MathTex(
                r"\textbf{(II)}\;\oint_C Q\,dy"
                r" = \iint_D \frac{\partial Q}{\partial x}\,dA",
                font_size=28, color=RED,
            ),
            MathTex(
                r"\textbf{(I)}+\textbf{(II)}"
                r" \Rightarrow \text{Green's Theorem}",
                font_size=24, color=PINKISHPURPLE,
            ),
        ).arrange(DOWN, buff=0.35)
        items.next_to(strat_title, DOWN, buff=0.4)

        self.play(Write(strat_title), run_time=0.5)
        self.play(LaggedStart(*[Write(it) for it in items], lag_ratio=0.5))
        self.wait(1)
        self.play(FadeOut(strat_title), FadeOut(items), run_time=0.5)

        # ── 4. Type I Region Visual  (~5 s) ──────────────────────
        sec = Text("Type I Region", font_size=30, color=YELLOW)
        sec.to_edge(UP, buff=0.5)

        axes = Axes(
            x_range=[-0.5, 5.5, 1],
            y_range=[-0.5, 4.5, 1],
            x_length=6.5,
            y_length=4,
            axis_config={"stroke_width": 1.5, "include_tip": True},
        ).shift(DOWN * 0.3)

        xa, xb = 1.0, 4.5
        g1f = lambda x: 0.5 + 0.3 * np.sin(2 * x)
        g2f = lambda x: 3.0 + 0.5 * np.sin(1.5 * x)

        g1 = axes.plot(g1f, x_range=[xa, xb], color=BLUE, stroke_width=3)
        g2 = axes.plot(g2f, x_range=[xa, xb], color=RED, stroke_width=3)
        region = axes.get_area(
            g2, x_range=[xa, xb], bounded_graph=g1,
            color=PINKISHPURPLE, opacity=0.25,
        )

        g1_lbl = MathTex(r"y=g_1(x)", font_size=20, color=BLUE)
        g1_lbl.next_to(axes.c2p(xb, g1f(xb)), RIGHT, buff=0.1)
        g2_lbl = MathTex(r"y=g_2(x)", font_size=20, color=RED)
        g2_lbl.next_to(axes.c2p(xb, g2f(xb)), RIGHT, buff=0.1)

        d_lbl = MathTex("D", font_size=30, color=WHITE)
        d_lbl.move_to(axes.c2p(2.8, 1.8))

        c1_lbl = MathTex("C_1", font_size=18, color=BLUE)
        c1_lbl.next_to(g1.point_from_proportion(0.5), DOWN, buff=0.1)
        c3_lbl = MathTex("C_3", font_size=18, color=RED)
        c3_lbl.next_to(g2.point_from_proportion(0.5), UP, buff=0.1)

        orient = MathTex(
            r"C = C_1\!+\!C_2\!+\!C_3\!+\!C_4"
            r"\;\text{(ccw)}",
            font_size=20,
        ).set_color_by_gradient(*cg)
        orient.to_edge(DOWN, buff=0.4)

        self.play(Write(sec), run_time=0.5)
        self.play(Create(axes), run_time=0.5)
        self.play(
            Create(g1), Create(g2),
            Write(g1_lbl), Write(g2_lbl),
        )
        self.play(
            FadeIn(region), Write(d_lbl),
            Write(c1_lbl), Write(c3_lbl),
            Write(orient),
        )
        self.wait(1)
        vis_group = VGroup(
            sec, axes, g1, g2, region, g1_lbl, g2_lbl,
            d_lbl, c1_lbl, c3_lbl, orient,
        )
        self.play(FadeOut(vis_group), run_time=0.5)

        # ── 5. Proof (I) — merged  (~10 s) ───────────────────────
        t5 = Text("Proof of (I)", font_size=28, color=YELLOW)
        t5.to_edge(UP, buff=0.5)
        goal = MathTex(
            r"\oint_C P\,dx \stackrel{?}{=}"
            r" -\iint_D \frac{\partial P}{\partial y}\,dA",
            font_size=30, color=BLUE,
        ).next_to(t5, DOWN, buff=0.3)

        self.play(Write(t5), Write(goal))
        self.wait(0.8)

        # Double integral side (FTC)
        sub_di = Text(
            "Double integral (Fubini + F.T.C.):",
            font_size=20, color=GREY_B,
        ).next_to(goal, DOWN, buff=0.3)

        di_result = MathTex(
            r"\iint_D \frac{\partial P}{\partial y}\,dA"
            r" = \int_a^b \!\Big["
            r" P(x,g_2) - P(x,g_1)"
            r" \Big] dx",
            font_size=24,
        ).next_to(sub_di, DOWN, buff=0.2)

        self.play(Write(sub_di), run_time=0.5)
        self.play(Write(di_result))
        self.wait(0.8)

        # Contour integral side
        sub_ci = Text(
            "Contour integral (dx = 0 on vertical segments):",
            font_size=20, color=GREY_B,
        ).next_to(di_result, DOWN, buff=0.3)

        ci_steps = VGroup(
            MathTex(
                r"\oint_C P\,dx"
                r" = \int_{C_1}\! P\,dx + \int_{C_3}\! P\,dx",
                font_size=24,
            ),
            MathTex(
                r"= -\!\int_a^b \!\Big["
                r" P(x,g_2) - P(x,g_1)"
                r" \Big] dx",
                font_size=24,
            ),
        ).arrange(DOWN, buff=0.2)
        ci_steps.next_to(sub_ci, DOWN, buff=0.2)

        self.play(Write(sub_ci), run_time=0.5)
        self.play(Write(ci_steps[0]))
        self.play(Write(ci_steps[1]))
        self.wait(0.5)

        # Conclusion
        conc = MathTex(
            r"\therefore\;\oint_C P\,dx"
            r" = -\iint_D \frac{\partial P}{\partial y}\,dA"
            r"\;\;\checkmark",
            font_size=26, color=BLUE,
        ).next_to(ci_steps, DOWN, buff=0.3)

        self.play(Write(conc))
        self.wait(0.8)
        self.play(FadeOut(VGroup(
            t5, goal, sub_di, di_result, sub_ci, ci_steps, conc,
        )), run_time=0.5)

        # ── 6. Proof (II) — brief  (~3.5 s) ──────────────────────
        t6 = Text("Proof of (II) — Analogous", font_size=28, color=YELLOW)
        t6.to_edge(UP, buff=0.5)

        ii_result = VGroup(
            MathTex(
                r"\text{Type II region: } h_1(y) \le x \le h_2(y)",
                font_size=24,
            ).set_color_by_gradient(*cg),
            MathTex(
                r"\oint_C Q\,dy"
                r" = \iint_D \frac{\partial Q}{\partial x}\,dA"
                r"\;\;\checkmark",
                font_size=26, color=RED,
            ),
        ).arrange(DOWN, buff=0.4)
        ii_result.next_to(t6, DOWN, buff=0.5)

        self.play(Write(t6), run_time=0.5)
        self.play(Write(ii_result[0]))
        self.play(Write(ii_result[1]))
        self.wait(0.5)
        self.play(FadeOut(VGroup(t6, ii_result)), run_time=0.5)

        # ── 7. Combining (I) + (II)  (~6 s) ──────────────────────
        t7 = Text("Combining (I) + (II)", font_size=30, color=YELLOW)
        t7.to_edge(UP, buff=0.6)

        id1 = MathTex(
            r"\textbf{(I):}\;\oint_C P\,dx"
            r" = -\iint_D \frac{\partial P}{\partial y}\,dA",
            font_size=26, color=BLUE,
        )
        id2 = MathTex(
            r"\textbf{(II):}\;\oint_C Q\,dy"
            r" = \iint_D \frac{\partial Q}{\partial x}\,dA",
            font_size=26, color=RED,
        )
        ids = VGroup(id1, id2).arrange(DOWN, buff=0.3)
        ids.next_to(t7, DOWN, buff=0.4)

        arrow_lbl = MathTex(
            r"\Downarrow", font_size=26, color=YELLOW,
        ).next_to(ids, DOWN, buff=0.25)

        result = MathTex(
            r"\oint_C (P\,dx + Q\,dy)"
            r" = \iint_D \left("
            r"\frac{\partial Q}{\partial x}"
            r" - \frac{\partial P}{\partial y}"
            r"\right) dA",
            font_size=30,
        ).set_color_by_gradient(*cg)
        result.next_to(arrow_lbl, DOWN, buff=0.25)

        rbox = SurroundingRectangle(
            result, color=PINKISHPURPLE, stroke_width=2, buff=0.2,
        )
        qed = MathTex(
            r"\blacksquare", font_size=32, color=WHITE,
        ).next_to(rbox, RIGHT, buff=0.15)

        self.play(Write(t7), run_time=0.5)
        self.play(Write(id1))
        self.play(Write(id2))
        self.play(Write(arrow_lbl), run_time=0.5)
        self.play(Write(result))
        self.play(Create(rbox), Write(qed), run_time=0.5)
        self.wait(1)
        self.play(FadeOut(VGroup(
            t7, ids, arrow_lbl, result, rbox, qed,
        )), run_time=0.5)

        # ── 8. 3D Curl Interpretation  (~7 s) ────────────────────
        t8 = Text("3D Interpretation", font_size=28, color=YELLOW)
        self.add_fixed_in_frame_mobjects(t8)
        t8.to_edge(UP, buff=0.35)

        curl_eq = MathTex(
            r"\oint_C \vec{F}\!\cdot d\vec{r}"
            r" = \iint_D"
            r" (\nabla\!\times\!\vec{F})\cdot\hat{k}\;dA",
            font_size=24,
        ).set_color_by_gradient(*cg)
        self.add_fixed_in_frame_mobjects(curl_eq)
        curl_eq.next_to(t8, DOWN, buff=0.2)

        self.play(Write(t8), Write(curl_eq))

        self.set_camera_orientation(phi=65 * DEGREES, theta=25 * DEGREES)

        axes3d = ThreeDAxes(
            x_range=[-3, 3], y_range=[-3, 3], z_range=[-0.5, 3],
            x_length=5.5, y_length=5.5, z_length=2.5,
            axis_config={"stroke_width": 1},
        ).shift(DOWN * 0.5)

        disk = Surface(
            lambda u, v: axes3d.c2p(
                v * np.cos(u), v * np.sin(u), 0,
            ),
            u_range=[0, TAU], v_range=[0, 1.8],
            checkerboard_colors=[BLUE_D, BLUE_E],
            fill_opacity=0.35, stroke_width=0,
            resolution=(24, 5),
        )

        bound3d = ParametricFunction(
            lambda t: axes3d.c2p(
                1.8 * np.cos(t), 1.8 * np.sin(t), 0,
            ),
            t_range=[0, TAU], color=YELLOW, stroke_width=3,
        )

        curl_arrows = VGroup()
        for r_val in [0, 0.7, 1.3]:
            n = max(1, int(4 * r_val / 1.3)) if r_val > 0 else 1
            for i in range(n):
                ang = i * TAU / n
                x, y = r_val * np.cos(ang), r_val * np.sin(ang)
                curl_arrows.add(Arrow3D(
                    start=axes3d.c2p(x, y, 0),
                    end=axes3d.c2p(x, y, 0.9),
                    color=RED, resolution=8,
                ))

        self.play(Create(axes3d), run_time=0.5)
        self.begin_ambient_camera_rotation(rate=0.12)
        self.play(DrawBorderThenFill(disk), Create(bound3d))
        self.play(
            LaggedStart(
                *[Create(a) for a in curl_arrows],
                lag_ratio=0.06,
            ),
        )
        self.wait(2)
        self.stop_ambient_camera_rotation()
        self.play(FadeOut(VGroup(
            axes3d, disk, bound3d, curl_arrows, t8, curl_eq,
        )), run_time=0.5)
        self.set_camera_orientation(phi=0, theta=-90 * DEGREES)

        # ── 9. Final Result  (~4 s) ──────────────────────────────
        final_lbl = Text("Green's Theorem", font_size=36, color=YELLOW)
        final_lbl.to_edge(UP, buff=1.5)

        final_eq = MathTex(
            r"\oint_C (P\,dx + Q\,dy)"
            r" = \iint_D \left("
            r"\frac{\partial Q}{\partial x}"
            r" - \frac{\partial P}{\partial y}"
            r"\right) dA",
            font_size=42,
        ).set_color_by_gradient(*cg)

        final_box = SurroundingRectangle(
            final_eq, color=PINKISHPURPLE, stroke_width=2.5, buff=0.5,
        )

        self.play(Write(final_lbl), run_time=0.5)
        self.play(Write(final_eq))
        self.play(Create(final_box), run_time=0.5)
        self.wait(1.5)
        self.play(
            FadeOut(final_lbl), FadeOut(final_eq), FadeOut(final_box),
            run_time=0.5,
        )

        # ── 10. Thanks  (~3 s) ───────────────────────────────────
        self.clear()
        thanks = MathTex(
            r"\text{Thanks for watching!}",
            font_size=70,
        ).set_color_by_gradient(BLUE, RED, PINKISHPURPLE)
        self.play(Write(thanks))
        self.wait(2)
