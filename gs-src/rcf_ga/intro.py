from h import S, plain, key, trap, note, h, p, ul, table

PART = "Part 0 — How GA Is Asked"
NAV = "Start Here"

SECTIONS = [

S("r-map", "Where GA Fits in the RCF Paper", (
plain("In the RCF Management Trainee test, general awareness (GA) is part of the <b>50 aptitude questions</b> (1 mark each), "
      "along with quant, reasoning and English. RCF does not publish how many are GA, so expect roughly 8–15. "
      "They are the <b>fastest marks</b> in the paper: you either know the fact or you skip it in a few seconds.",
      analogy="GA in a PSU paper is like a company induction quiz: about a third is the company and its industry, the rest is the news.")
+ table(["What is asked", "Section", "Priority"],
  ["RCF itself — history, Navratna, CMD, plants, brands", "[[r-profile]], [[r-plants]], [[r-rcf-news]]", "Very high (also the interview)"],
  ["Ministry, other fertilizer companies, cooperatives", "[[r-peers]]", "High"],
  ["Fertilizer policy, prices, subsidy, imports, plants, nano", "[[r-fert-policy]]–[[r-fert-nano]]", "High"],
  ["PSUs (Ratna status) and business news", "[[r-ratna]], [[r-business]]", "High"],
  ["Current affairs (appointments, awards, sports, economy, summits)", "[[r-ca-people]], [[r-ca-economy]]", "High"],
  ["IT and tech news (you are an IT candidate)", "[[r-tech-ai]], [[r-tech-law]], [[r-tech-dpi]]", "Medium–High"],
  ["Chemistry of fertilizers; static GK; full forms", "[[r-chem]], [[r-static]]", "Medium"])
+ h("How to use this page")
+ ul("Every section ends with a <b>Most likely to be asked</b> box. With little time, read only those boxes — they take about 30 minutes.",
     "Facts that change are dated as of <b>2 December 2026</b>. Check the RCF board page and the news in the week of the exam.",
     "The call letter can be downloaded until <b>11 Dec 2026</b>, so the test is near. Spend <b>15–20 minutes a day</b> on GA; the IT part (2 marks each) still matters most.",
     "The interview (20% of final merit) will ask about RCF, the fertilizer sector and how IT can help a fertilizer company (ERP, SAP, iFMS/DBT, cyber security, plant automation).")
+ h("3-day GA plan")
+ table(["Day", "Read", "Sections"],
  ["1", "RCF + fertilizer sector", "[[r-profile]]–[[r-fert-nano]]"],
  ["2", "PSU, current affairs, IT awareness", "[[r-ratna]]–[[r-tech-dpi]]"],
  ["3", "Chemistry, static GK, then every 'Most likely' box once more", "[[r-chem]], [[r-static]]"])
)),
]
