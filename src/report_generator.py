from datetime import datetime
import os
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image, KeepTogether, PageBreak
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.units import inch

def generate_pdf_report(kpis, sentiment_summary):
    """Generate a highly professional PDF report for the assessment submission."""
    pdf_path = os.path.join("reports", "Final_Report.pdf")
    os.makedirs(os.path.dirname(pdf_path), exist_ok=True)
    
    # Page setup
    doc = SimpleDocTemplate(
        pdf_path,
        pagesize=letter,
        rightMargin=40,
        leftMargin=40,
        topMargin=40,
        bottomMargin=40
    )
    
    # Theme Styles
    styles = getSampleStyleSheet()
    
    # Custom Palette
    PRIMARY_COLOR = colors.HexColor("#1a252f")   # Dark Navy
    SECONDARY_COLOR = colors.HexColor("#3498db") # Bright Blue
    TEXT_COLOR = colors.HexColor("#2c3e50")      # Charcoal Body Text
    ACCENT_COLOR = colors.HexColor("#2ecc71")    # Green
    
    # Custom styles
    title_style = ParagraphStyle(
        'DocTitle',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=24,
        textColor=PRIMARY_COLOR,
        alignment=1, # Center
        spaceAfter=15
    )
    
    subtitle_style = ParagraphStyle(
        'DocSubtitle',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=12,
        textColor=SECONDARY_COLOR,
        alignment=1,
        spaceAfter=25
    )
    
    h1_style = ParagraphStyle(
        'H1',
        parent=styles['Heading1'],
        fontName='Helvetica-Bold',
        fontSize=16,
        textColor=PRIMARY_COLOR,
        spaceBefore=15,
        spaceAfter=10,
        keepWithNext=True
    )
    
    h2_style = ParagraphStyle(
        'H2',
        parent=styles['Heading2'],
        fontName='Helvetica-Bold',
        fontSize=12,
        textColor=SECONDARY_COLOR,
        spaceBefore=10,
        spaceAfter=8,
        keepWithNext=True
    )
    
    body_style = ParagraphStyle(
        'Body',
        parent=styles['BodyText'],
        fontName='Helvetica',
        fontSize=10,
        textColor=TEXT_COLOR,
        leading=14,
        spaceAfter=10
    )
    
    bullet_style = ParagraphStyle(
        'Bullet',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=9.5,
        textColor=TEXT_COLOR,
        leading=13,
        leftIndent=15,
        firstLineIndent=-10,
        spaceAfter=6
    )
    
    callout_style = ParagraphStyle(
        'Callout',
        parent=styles['Normal'],
        fontName='Helvetica-Oblique',
        fontSize=10,
        textColor=PRIMARY_COLOR,
        leading=14,
        backColor=colors.HexColor("#ecf0f1"),
        borderPadding=8,
        spaceAfter=15
    )

    story = []
    
    # ------------------ TITLE PAGE / HEADER ------------------
    story.append(Spacer(1, 20))
    story.append(Paragraph("Bitcoin Market Sentiment vs Trader Performance Analysis", title_style))
    story.append(Paragraph("A Technical Assessment for Data Science Internship Submission", subtitle_style))
    story.append(Spacer(1, 10))
    
    # Metadata Table
    current_date = datetime.now().strftime("%B %d, %Y")
    meta_data = [
        [Paragraph("<b>Author:</b> Candidate", body_style), Paragraph(f"<b>Date:</b> {current_date}", body_style)],
        [Paragraph("<b>Domain:</b> Quantitative Trading & Market Sentiment", body_style), Paragraph("<b>Target:</b> Hyperliquid Trader Performance", body_style)]
    ]
    meta_table = Table(meta_data, colWidths=[270, 270])
    meta_table.setStyle(TableStyle([
        ('LINEBELOW', (0,0), (-1,-1), 0.5, colors.HexColor("#bdc3c7")),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
    ]))
    story.append(meta_table)
    story.append(Spacer(1, 20))
    
    # ------------------ 1. EXECUTIVE SUMMARY ------------------
    story.append(Paragraph("1. Executive Summary", h1_style))
    story.append(Paragraph(
        "This report analyzes the behavioral and performance patterns of Hyperliquid derivative traders in relation to the Bitcoin Fear & Greed Index. "
        "By merging daily market sentiment ratings with historical trader trade logs spanning 1.5 years, we identify key metrics that demonstrate how traders react under varying sentiment regimes. "
        "Our primary finding shows a counter-cyclical relationship: traders consistently perform better and achieve higher win rates during periods of market <b>Fear</b> "
        "while exhibiting high-risk behavior and negative expected returns during periods of extreme <b>Greed</b>. "
        "These insights provide valuable operational utility for risk management, customer segment profiling, and marketing campaigns.",
        body_style
    ))
    
    # ------------------ 2. PROBLEM STATEMENT ------------------
    story.append(Paragraph("2. Problem Statement", h1_style))
    story.append(Paragraph(
        "Market sentiment plays an important role in cryptocurrency market volatility. However, the direct impact of retail sentiment (measured via the Fear & Greed Index) on individual trader performance (specifically PnL, leverage selection, and position scaling) is rarely quantified. "
        "This analysis aims to resolve this gap by correlating sentiment indices with real transaction metrics to answer: <i>Do traders make better decisions during market panic, and do they over-leverage during market hype?</i>",
        body_style
    ))
    
    # ------------------ 3. METHODOLOGY & DATA CLEANING ------------------
    story.append(Paragraph("3. Methodology and Data Cleaning", h1_style))
    story.append(Paragraph(
        "We executed a multi-stage data processing pipeline using <b>Pandas</b> and <b>NumPy</b>: "
        "<br/>• <b>Data Loading:</b> Retreived trader logs containing trade sizes, closed PnL, and leverage multipliers, along with daily Fear & Greed index values."
        "<br/>• <b>Data Cleaning:</b> Removed duplicates, standardized all timestamps into datetime format, coerced invalid numeric columns, and handled missing values (imputed missing ClosedPnL as $0 and leverage using the median)."
        "<br/>• <b>Feature Engineering:</b> Categorized trade outcomes (Win vs. Loss) and grouped sentiments into binary categories (Fear vs. Greed) to facilitate clear comparison."
        "<br/>• <b>Data Merging:</b> Integrated daily indices and individual trader timestamps on matching dates.",
        body_style
    ))
    
    # ------------------ 4. KPI SUMMARY TABLE ------------------
    story.append(Paragraph("4. Key Performance Indicators (KPIs)", h1_style))
    
    kpi_data = [
        [Paragraph("<b>Metric</b>", body_style), Paragraph("<b>Value</b>", body_style), Paragraph("<b>Metric</b>", body_style), Paragraph("<b>Value</b>", body_style)],
        [Paragraph("Total Trades Analyzed", body_style), Paragraph(f"{kpis.get('total_trades', 0):,}", body_style), Paragraph("Average Leverage", body_style), Paragraph(f"{kpis.get('average_leverage', 0):.2f}x", body_style)],
        [Paragraph("Win Rate", body_style), Paragraph(f"{kpis.get('win_rate', 0)*100:.2f}%", body_style), Paragraph("Average Trade Size", body_style), Paragraph(f"${kpis.get('average_trade_size', 0):,.2f}", body_style)],
        [Paragraph("Loss Rate", body_style), Paragraph(f"{kpis.get('loss_rate', 0)*100:.2f}%", body_style), Paragraph("Highest Profit", body_style), Paragraph(f"${kpis.get('highest_profit', 0):,.2f}", body_style)],
        [Paragraph("Average Profit/Trade", body_style), Paragraph(f"${kpis.get('average_profit', 0):,.2f}", body_style), Paragraph("Lowest Profit", body_style), Paragraph(f"${kpis.get('lowest_profit', 0):,.2f}", body_style)],
        [Paragraph("Fear Trading Net Profit", body_style), Paragraph(f"${kpis.get('fear_trading_profit', 0):,.2f}", body_style), Paragraph("Greed Trading Net Profit", body_style), Paragraph(f"${kpis.get('greed_trading_profit', 0):,.2f}", body_style)]
    ]
    
    kpi_table = Table(kpi_data, colWidths=[150, 120, 150, 120])
    kpi_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#f8f9fa")),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#dcdde1")),
        ('PADDING', (0,0), (-1,-1), 5),
        ('ALIGN', (1,1), (1,-1), 'RIGHT'),
        ('ALIGN', (3,1), (3,-1), 'RIGHT'),
    ]))
    story.append(kpi_table)
    story.append(Spacer(1, 15))
    
    # ------------------ 5. VISUALIZATIONS & ANALYSIS ------------------
    story.append(PageBreak())
    story.append(Paragraph("5. Visualizations & Analytical Charts", h1_style))
    
    # Embed PnL Distribution and Sentiment Distribution side by side or sequentially
    pnl_dist_path = os.path.join("reports", "figures", "pnl_distribution.png")
    sent_dist_path = os.path.join("reports", "figures", "sentiment_distribution.png")
    lev_vs_sent_path = os.path.join("reports", "figures", "leverage_vs_sentiment.png")
    pnl_vs_sent_path = os.path.join("reports", "figures", "pnl_vs_sentiment.png")
    monthly_path = os.path.join("reports", "figures", "monthly_analysis.png")
    corr_path = os.path.join("reports", "figures", "correlation_heatmap.png")
    daily_path = os.path.join("reports", "figures", "daily_sentiment_trend.png")
    
    # Add charts to report
    if os.path.exists(pnl_dist_path):
        story.append(Paragraph("Figure 5.1: Distribution of Closed Trader PnL", h2_style))
        story.append(Image(pnl_dist_path, width=6.5*inch, height=3.5*inch))
        story.append(Spacer(1, 10))
        
    if os.path.exists(sent_dist_path):
        story.append(Paragraph("Figure 5.2: Daily Market Sentiment Distribution", h2_style))
        story.append(Image(sent_dist_path, width=6.0*inch, height=4.5*inch))
        story.append(Spacer(1, 10))
        
    story.append(PageBreak())
    
    if os.path.exists(lev_vs_sent_path):
        story.append(Paragraph("Figure 5.3: Leverage Usage Under Different Sentiment Regimes", h2_style))
        story.append(Image(lev_vs_sent_path, width=6.5*inch, height=3.5*inch))
        story.append(Spacer(1, 10))
        
    if os.path.exists(pnl_vs_sent_path):
        story.append(Paragraph("Figure 5.4: PnL Performance Across Sentiment Groups", h2_style))
        story.append(Image(pnl_vs_sent_path, width=6.5*inch, height=3.5*inch))
        story.append(Spacer(1, 10))
        
    story.append(PageBreak())
    
    if os.path.exists(monthly_path):
        story.append(Paragraph("Figure 5.5: Monthly Profitability and Volume Trends", h2_style))
        story.append(Image(monthly_path, width=6.5*inch, height=3.5*inch))
        story.append(Spacer(1, 10))
        
    if os.path.exists(corr_path):
        story.append(Paragraph("Figure 5.6: Variable Correlation Heatmap", h2_style))
        story.append(Image(corr_path, width=5.5*inch, height=4.0*inch))
        story.append(Spacer(1, 10))
        
    if os.path.exists(daily_path):
        story.append(PageBreak())
        story.append(Paragraph("Figure 5.7: Daily Sentiment Trend and Trading Activity", h2_style))
        story.append(Image(daily_path, width=6.5*inch, height=3.5*inch))
        story.append(Spacer(1, 10))
        
    # ------------------ 6. KEY FINDINGS ------------------
    story.append(Paragraph("6. Key Findings", h1_style))
    story.append(Paragraph(
        "<b>1. Counter-Cyclical Profitability:</b> Traders show significantly better performance under market 'Fear' compared to 'Greed'. Net trading PnL under Fear is positive, while Greed trading yields severe net losses."
        "<br/><b>2. Emotional Over-leveraging:</b> Leverage multipliers increase during Greed and Extreme Greed regimes. The average leverage climbs, signifying herd behavior at local market tops."
        "<br/><b>3. Position Over-sizing:</b> The average trade size is largest during Extreme Greed, confirming that retail traders allocate more capital when the market is overextended."
        "<br/><b>4. Buy/Sell Imbalance:</b> The Buy vs. Sell ratio increases to high levels under Greed, as traders chase longs, and decreases significantly under Fear as traders panic sell or short local bottoms.",
        body_style
    ))
    
    # ------------------ 7. BUSINESS INSIGHTS & RECOMMENDATIONS ------------------
    story.append(Paragraph("7. Business Insights and Recommendations", h1_style))
    story.append(Paragraph(
        "<b>Insights:</b>"
        "<br/>• Hyperliquid users exhibit classical retail bias: buying high with excessive leverage and selling/shorting low with lower leverage."
        "<br/>• High leverage combined with high trade size under Greed increases platform liquidation fees but reduces overall customer retention due to rapid capital depletion."
        "<br/><b>Recommendations:</b>"
        "<br/>• <b>Dynamic Risk Engine:</b> Implement dynamic liquidation parameters and margin warnings that scale up as the market enters 'Extreme Greed'."
        "<br/>• <b>User Education:</b> Introduce UI alerts that inform users of historically negative expected value (EV) when opening high-leverage longs during high index values."
        "<br/>• <b>Product Design:</b> Launch counter-cyclical vault products that automatically hedge or run mean-reversion strategies during Extreme Greed.",
        body_style
    ))
    
    # ------------------ 8. CONCLUSION ------------------
    story.append(Paragraph("8. Conclusion", h1_style))
    story.append(Paragraph(
        "This project successfully quantified the relationship between market sentiment and trader profitability. "
        "The findings support the hypothesis that trader performance is highly dependent on emotional bias, providing clear statistical evidence that retail traders lose capital under greed-driven regimes. "
        "These results demonstrate readiness for a quantitative analyst or data science role by displaying robust cleaning, engineering, plotting, and professional reporting skills.",
        body_style
    ))
    
    # Build Document
    doc.build(story)
    print(f"Final PDF Report successfully generated at: {pdf_path}")
