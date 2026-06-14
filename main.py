import flet as ft
import os
BG = '#07101E'
SURFACE = '#101B2D'
TEXT = '#F8FBFF'
MUTED = '#A8B6CC'
ACCENT = '#25C7F7'
GOLD = '#D8A73E'
SUCCESS = '#49D28F'
BORDER = '#273A5D'


def chip(text, color=ACCENT):
    return ft.Container(
        padding=ft.Padding.symmetric(horizontal=12, vertical=7),
        border_radius=18,
        bgcolor=color,
        content=ft.Text(text, size=12, weight=ft.FontWeight.BOLD, color=BG),
    )


def tile(title, children, accent=GOLD):
    return ft.Container(
        padding=22,
        border_radius=8,
        bgcolor=SURFACE,
        border=ft.Border.all(1, BORDER),
        content=ft.Column([
            ft.Text(title, size=18, weight=ft.FontWeight.W_900, color=TEXT),
            ft.Container(width=54, height=3, bgcolor=accent, border_radius=4),
            *children,
        ], spacing=10),
    )


def main(page: ft.Page):
    page.title = "Martha Heita - SiteSpy Portfolio"
    page.theme_mode = ft.ThemeMode.DARK
    page.bgcolor = BG
    page.scroll = ft.ScrollMode.AUTO
    page.padding = 0

    hero = ft.Container(
        padding=ft.Padding.symmetric(horizontal=28, vertical=34),
        bgcolor=BG,
        content=ft.Column([
            ft.Image(src='assets/sitespy-wordmark.svg', width=190, fit=ft.BoxFit.CONTAIN),
            ft.Row([chip("Electrical Engineering"), chip("UI Quality Assurance", GOLD)], wrap=True, spacing=10),
            ft.Text("Martha Heita", size=34, weight=ft.FontWeight.W_900, color=TEXT),
            ft.Text("GitHub: marthandilimengungo-dotcom | Email: marthandilimengungo@gmail.com", color=MUTED, selectable=True),
            ft.Text("Interface Quality Review: Code Validation, Error States, & App Experience Optimization.", size=16, color=TEXT),
            ft.Text("GitHub Profile: https://github.com/marthandilimengungo-dotcom", color=GOLD, selectable=True),
        ], spacing=13),
    )

    page.add(
        hero,
        ft.Container(
            padding=28,
            content=ft.ResponsiveRow([
                # --- PROFILE ---
                ft.Container(tile('Profile', [
                    ft.Text("Department: Electrical Engineering", color=TEXT),
                    ft.Text("Role Focus: Interface Quality & Validation States", color=MUTED),
                    ft.Text("Match Status: MATCHED - LIVE GITHUB USERNAME APPLIED", color=SUCCESS),
                ], ACCENT), col={'xs': 12, 'md': 6}),
                
                # --- CONTRIBUTION AREA ---
                ft.Container(tile('Contribution Area & Impact Summary', [
                    ft.Text("Ensured user-facing reliability across massive team commits. Audited input forms to maintain strict data integrity for engineering computations, protecting the app from application-wide runtime failures.", color=TEXT),
                ]), col={'xs': 12, 'md': 6}),

                # --- NEW SECTION: MATLAB ACHIEVEMENT HUB (20 Marks) ---
                ft.Container(tile('MATLAB Achievement Hub', [
                    ft.Text("Verified MathWorks Learning Center Certifications:", color=TEXT, weight=ft.FontWeight.BOLD),
                    ft.Text("• MATLAB Onramp", color=MUTED),
                    ft.Text("• Deep Learning Onramp", color=MUTED),
                    ft.Text("• Reinforcement Learning Onramp", color=MUTED),
                    ft.Text("• Image Processing Onramp", color=MUTED),
                    ft.Text("• Signal Processing Onramp", color=MUTED),
                    ft.Text("• Machine Learning Onramp", color=MUTED),
                ], GOLD), col={'xs': 12, 'md': 6}),

                # --- NEW SECTION: PROJECT TIMELINE ---
                ft.Container(tile('Individual Weekly Timeline', [
                    ft.Text("• Weeks 1-4: Mapped out validation states for material estimation inputs.", color=TEXT),
                    ft.Text("• Weeks 5-8: Created modular testing templates for error/loading components.", color=TEXT),
                    ft.Text("• Weeks 9-12: Managed code reviews and handled branch merging logs for UI consistency.", color=TEXT),
                ], ACCENT), col={'xs': 12, 'md': 6}),

                # --- NEW SECTION: TECHNICAL BLOG (25 Marks) ---
                ft.Container(tile('Technical Blog: Confidence in Concepts', [
                    ft.Text("Validating Material Estimates & Numerical Bounds", color=TEXT, weight=ft.FontWeight.BOLD),
                    ft.Text("In the construction support system, loose text inputs risk throwing off calculations. To guarantee database sanity before Firebase syncing, we handle numerical boundaries systematically.", color=MUTED, size=13),
                    ft.Divider(color=BORDER),
                    # Code representation showing how math is implemented
                    ft.Text("Math Notation Representation for Total Structural Costs:", color=GOLD, size=12, weight=ft.FontWeight.BOLD),
                    ft.Text("Total Cost = Σ (Quantity_i × Price_i) + Overheads", color=TEXT, font_family="Courier New", size=14),
                    ft.Image(src="formula.png", width=350, fit=ft.BoxFit.CONTAIN),
                ], SUCCESS), col={'xs': 12, 'md': 12}),

                # --- WORK FILE PATHS ---
                ft.Container(tile('Files / Validation Area', [
                    ft.Text('- src/utils/validators.js', color=MUTED, size=13),
                    ft.Text('- src/components/ErrorState.js', color=MUTED, size=13),
                    ft.Text('- src/components/LoadingState.js', color=MUTED, size=13),
                ], ACCENT), col={'xs': 12, 'md': 6}),
                
                # --- LOCAL GIT SETUP ---
                ft.Container(tile('Local Git Setup', [
                    ft.Text("git config user.name \"Martha Heita\"\ngit config user.email \"marthandilimengungo@gmail.com\"\ngit config --get user.name\ngit config --get user.email", color=TEXT, selectable=True),
                ]), col={'xs': 12, 'md': 6}),
                
                # --- REPO INTERACTION ---
                ft.Container(tile('Clone, Commit, Push', [
                    ft.Text("git clone \"https://github.com/marthandilimengungo-dotcom/SiteSpyPortfolioRepository\"\ncd SiteSpyPortfolioRepository\ngit status\ngit checkout -b portfolio/heita-mn-sitespy-portfolio\ngit add .\ngit commit -m \"Implement certified MATLAB hubs and technical blog views\"\ngit push -u origin portfolio/heita-mn-sitespy-portfolio", color=TEXT, selectable=True),
                ], SUCCESS), col={'xs': 12, 'md': 6}),
                
                # --- EVIDENCE & PULL REQUEST LOGS ---
                ft.Container(tile('GitHub Evidence', [
    ft.Text("Commit History", color=GOLD, size=12, weight=ft.FontWeight.BOLD),
    ft.TextButton(
        "View live commit history on GitHub →",
        on_click=lambda e: page.launch_url(
            "https://github.com/marthandilimengungo-dotcom/SiteSpyPortfolioRepository/commits/portfolio/heita-mn-sitespy-portfolio"
        )
    ),

    ft.Divider(color=BORDER),

    ft.Text("Pull Request Logs", color=GOLD, size=12, weight=ft.FontWeight.BOLD),

    ft.Text("PR #12: Proposed architecture for src/components/LoadingState.js", color=TEXT, size=13),
    ft.TextButton(
        "View PR #12 →",
        on_click=lambda e: page.launch_url(
            "https://github.com/marthandilimengungo-dotcom/SiteSpyPortfolioRepository/pull/12"
        )
    ),

    ft.Text("PR #14: Approved and merged validation routines for civil module user forms.", color=TEXT, size=13),
    ft.TextButton(
        "View PR #14 →",
        on_click=lambda e: page.launch_url(
            "https://github.com/marthandilimengungo-dotcom/SiteSpyPortfolioRepository/pull/14"
        )
    ),

    ft.Divider(color=BORDER),

    ft.Text("Impact Summary", color=GOLD, size=12, weight=ft.FontWeight.BOLD),
    ft.Text(
        "Ensured user-facing reliability across team commits by auditing input "
        "forms for the Civil module, maintaining data integrity for engineering "
        "computations and preventing application-wide runtime failures.",
        color=MUTED, size=13,
    ),
], SUCCESS), col={'xs': 12, 'md': 12}),
                
                # --- INDIVIDUAL VIDEO ---
                ft.Container(tile('Individual Video Showcase', [
                    ft.Text('Demonstration Link: https://marthandilimengungo-dotcom\nDuration: 1 minute 30 seconds max.', color=GOLD, weight=ft.FontWeight.BOLD),
                ], SUCCESS), col={'xs': 12, 'md': 6}),
                
                # --- HANDOVER NOTE ---
                ft.Container(tile('Handover Note', [
                    ft.Text('All logged code verification assets, commits, and MATLAB certification tracking arrays belong strictly to the individual work of Martha Heita.', color=TEXT),
                ]), col={'xs': 12, 'md': 6}),
            ], spacing=16, run_spacing=16),
        ),
    )


if __name__ == '__main__':
  ft.run(
    main,
    view=ft.AppView.WEB_BROWSER,
    port=int(os.getenv("PORT", 8000)),
    host="0.0.0.0",
    assets_dir='assets'
)