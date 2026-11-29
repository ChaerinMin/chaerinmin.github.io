---
permalink: /
title: ""
excerpt: ""
author_profile: true
redirect_from: 
  - /about/
  - /about.html
---

{% if site.google_scholar_stats_use_cdn %}
{% assign gsDataBaseUrl = "https://cdn.jsdelivr.net/gh/" | append: site.repository | append: "@" %}
{% else %}
{% assign gsDataBaseUrl = "https://raw.githubusercontent.com/" | append: site.repository | append: "/" %}
{% endif %}
{% assign url = gsDataBaseUrl | append: "google-scholar-stats/gs_data_shieldsio.json" %}

<span class='anchor' id='about-me'></span>

<!-- # About  -->

I am a 4th-year PhD student in Computer Science at [Brown University](https://www.brown.edu/), advised by [Prof. Srinath Sridhar](https://cs.brown.edu/people/ssrinath/index.html) at the [Interactive 3D Vision & Learning Lab](https://ivl.cs.brown.edu/).
<!-- My research focuses on <span style="background: #2c3e50; color: #fff; font-weight: 700; padding: 2px 9px; border-radius: 4px; font-size: 0.85em; letter-spacing: 0.6px; text-transform: uppercase;">Spatial Intelligence</span>: building AI systems that can perceive, generate, and reason the space and time of the 3D physcial world. -->
I spent Summer 2025 and 2026 at Google as a Student Researcher.
Previsouly, I received my M.S. in Computer Science at [Hanyang University](https://www.hanyang.ac.kr/web/eng), advised by [Prof. Jongwoo Lim](https://rvlab.snu.ac.kr/people/jwlim).
I completed my B.S. at [University of Seoul](https://www.uos.ac.kr/en/main.do).

<!-- intro-end -->

# Research Focus

<div class="research-focus">
  <div class="research-focus__cards">
    <div class="research-focus__card research-focus__card--perception">
      <h2>Perception <span class="research-focus__amp">&amp;</span> 3D Scene</h2>
      <p>Context-aware spatial perception (camera, depth, and flow) and its scene representations</p>
    </div>
    <div class="research-focus__card research-focus__card--generation">
      <h2>Generation <span class="research-focus__amp">&amp;</span> 4D Editing</h2>
      <p>Controllable generation of images and editing of dynamic 3D scenes</p>
    </div>
  </div>
  <div class="research-focus__card research-focus__direction">
    <h2>What’s next</h2>
    <p>Context-rich spatial reasoning for dynamic world</p>
  </div>
</div>

# News 📌
- **July 2026** Selected as a [Outstanding Reviewer](https://eccv.ecva.net/Conferences/2026/ProgramCommittee#outstanding-reviewer) of ECCV 2026.
- **June 2026** [MotionSplicer](https://ivl.cs.brown.edu/motionsplicer/) accepted to ECCV 2026.
- **May 2026** Returned to [Google](https://about.google/) as a Student Researcher.

<details>
  <summary> &nbsp; Show more</summary>

  <article markdown="1" class="post-content">
  - **January 2026** [SLoFT](http://127.0.0.1:4000/pdf/sloft.pdf) accepted to ICRA 2026.
  - **December 2025** [1st 4DWorldModels workshop](https://ivl.cs.brown.edu/4dworldmodels) accepted to CVPR 2026.
  - **May 2025** Selected as a [Outstanding Reviewer](https://cvpr.thecvf.com/Conferences/2025/ProgramCommittee#all-outstanding-reviewer) of CVPR 2025.
  - **June 2025** Joined [Google](https://about.google/) as a Student Researcher.
  - **April 2025** [FoundHand](https://arxiv.org/abs/2412.02690) accepted to CVPR 2025 as Highlight.
  - **June 2024** [TSDF-Sampling](https://ieeexplore.ieee.org/abstract/document/10802100) accepted to IROS 2024.
  <!-- - *2024.04*: Presented GenHeld at [**NASA event**](pdf/nasa.pdf) and [**NYC Vision Day**](pdf/nyc.pdf). -->
  - **June 2023** Successfully defended my [Master's thesis](pdf/thesis.pdf).
  <!-- and joined [Interactive 3D Vision & Learning Lab](https://ivl.cs.brown.edu/). -->
  - **January 2023** [MLOF](https://openaccess.thecvf.com/content/WACV2023/html/Min_Meta-Learning_for_Adaptation_of_Deep_Optical_Flow_Networks_WACV_2023_paper.html) accepted to WACV 2023.
  - **December 2022** Awarded LG Electronics Scholarship (9M KRW).
  <!-- - *2022.03*: Recieved a [**patent**](pdf/patent.pdf) about event cameras.  -->
  <!-- &nbsp;🎉🎉 -->
  </article>
</details>

# Publications 

<div class="publication-filters" role="group" aria-label="Filter publications by research area" hidden>
  <button type="button" data-filter="all" aria-pressed="true">All</button>
  <button type="button" data-filter="perception" aria-pressed="false">Perception &amp; 3D Scene</button>
  <button type="button" data-filter="generation" aria-pressed="false">Generation &amp; 4D Editing</button>
</div>

<div class='paper-box' data-research-area='generation'><div class='paper-box-image'><div><div class="badge">ECCV 2026</div><img src='images/motionsplicer.gif' alt="sym" width="90%"></div></div>
<div class='paper-box-text' markdown="1">

## [MotionSplicer: Part-Based Motion Editing for 4D Volumetric Videos]()

**Chaerin Min**, Praccho Muna-McQuay, Tao Lu, James Tompkin, Srinath Sridhar

<span style="color:black">ECCV 2026</span> <!--<span style="color:brown">oral pitch</span>-->

[**Paper**](pdf/motionsplicer.pdf) [**Project**](https://ivl.cs.brown.edu/motionsplicer/)  [**Code**](https://github.com/ChaerinMin/MotionSplicer)
</div>
</div>

<div class='paper-box' data-research-area='perception'><div class='paper-box-image'><div><div class="badge">ICRA 2026</div><img src='images/SLoFT_loop.gif' alt="sym" width="90%"></div></div>
<div class='paper-box-text' markdown="1">


## [SLoFT: End-to-End Semantic Localization with Floorplan and Transformer]()

**Chaerin Min**, Hongsheng Yu, Fengtao Fan, Srinath Sridhar, Qiuxuan Wu, Chao Guo

<span style="color:black">ICRA 2026</span> <!--<span style="color:brown">oral pitch</span>-->

[**Paper**](pdf/sloft.pdf)  [**Video**](images/SLoFT.mp4)  [**Poster**](pdf/sloft_poster.pdf)
</div>
</div>

<!-- <div class='paper-box'><div class='paper-box-image'><div><img src='images/genheld.png' alt="sym" width="100%"></div></div>
<div class='paper-box-text' markdown="1"> -->


<div class='paper-box' data-research-area='generation'><div class='paper-box-image'><div><div class="badge">CVPR 2025</div><img src='images/foundhand.jpg' alt="sym" width="90%"></div></div>
<div class='paper-box-text' markdown="1">

## [FoundHand: Large-Scale Domain-Specific Learning for Controllable Hand Image Generation](https://arxiv.org/abs/2412.02690)

Kefan Chen$$^*$$, **Chaerin Min$$^*$$**, Linguang Zhang, Shreyas Hampali, Cem Keskin, Srinath Sridhar

<span style="color:black">CVPR 2025 <span class="recognition-chip">Highlight</span></span> (Top <span style="color:#CC0000">2.98%</span> of valid submissions)

<!-- <span style="color:grey">In Submission</span> -->
[**Paper**](https://arxiv.org/abs/2412.02690) [**Project**](https://ivl.cs.brown.edu/research/foundhand.html) [**Code**](https://github.com/arthurchen0518/FoundHand) [**Demo**](https://huggingface.co/spaces/Chaerin5/FoundHand)

</div>
</div>

<!-- <div class='paper-box'>
<div class='paper-box-image'><div><img src='images/genheld.png' alt="sym" width="90%"></div></div>
<div class='paper-box-text' markdown="1">

## [GenHeld: Generating and Editing Handheld Objects](https://arxiv.org/abs/2406.05059)

**Chaerin Min**, Srinath Sridhar -->

<!-- <span style="color:grey">In Submission</span> -->

<!-- [**Paper**](https://arxiv.org/abs/2406.05059)  -->
<!-- [**Project**](https://ivl.cs.brown.edu/research/genheld.html) [**Code**](https://github.com/ChaerinMin/GenHeld) -->

<!-- </div>
</div> -->

<div class='paper-box' data-research-area='perception'><div class='paper-box-image'><div><div class="badge">IROS 2024</div><img src='images/tsdf.gif' alt="sym" width="90%"></div></div>
<div class='paper-box-text' markdown="1">


## [Fast Spatial Reasoning of Implicit 3D maps through Explicit Near-Far Sampling Range Prediction](https://ieeexplore.ieee.org/abstract/document/10802100)

**Chaerin Min**$$^*$$, Sehyun Cha$$^*$$, Changhee Won, Jongwoo Lim

<span style="color:black">IROS 2024</span> <!--<span style="color:brown">oral pitch</span>-->

[**Paper**](https://ieeexplore.ieee.org/abstract/document/10802100) [**Project**](https://chaerinmin.github.io/TSDF-sampling/) <strong><span class='show_paper_citations' data='DhtAFkwAAAAJ:ALROH1vI_8AC'></span></strong> [**Code**](https://github.com/ChaerinMin/TSDF-sampling)

</div>
</div>

<div class='paper-box' data-research-area='perception'><div class='paper-box-image'><div><div class="badge">WACV 2023</div><img src='images/mlof.png' alt="sym" width="90%"></div></div>
<div class='paper-box-text' markdown="1">

## [Meta-Learning for Adaptation of Deep Optical Flow Networks](https://openaccess.thecvf.com/content/WACV2023/html/Min_Meta-Learning_for_Adaptation_of_Deep_Optical_Flow_Networks_WACV_2023_paper.html)

**Chaerin Min**, Tae Hyun Kim, Jongwoo Lim

<span style="color:black">WACV 2023</span>

[**Paper**](https://openaccess.thecvf.com/content/WACV2023/html/Min_Meta-Learning_for_Adaptation_of_Deep_Optical_Flow_Networks_WACV_2023_paper.html) [**Video**](https://youtu.be/07pSNV6rBj4) [**Code**](https://github.com/ChaerinMin/MLOF)

<strong><span class='show_paper_citations' data='DhtAFkwAAAAJ:ALROH1vI_8AC'></span></strong>
<!-- - Lorem ipsum dolor sit amet, consectetur adipiscing elit. Vivamus ornare aliquet ipsum, ac tempus justo dapibus sit amet.  -->
</div>
</div>
# Experiences
<div class="experience-timeline">
<div class="experience-timeline__item" style="display: flex; align-items: center; margin-bottom: 20px; margin-top: 20px;">
  <img src="images/google_logo.jpg" alt="logo" style="margin-right: 45px; margin-left: 25px; width: 130px;" />
  <div class="experience-timeline__content" style="text-align: left; line-height: 1.2;">
    <div class="experience-timeline__heading">
      <p class="experience-timeline__name">Google</p>
      <p class="experience-timeline__date">June 2025 - Sep. 2025, May 2026 - Dec. 2026</p>
    </div>
    <p style="font-size: 1.0em;">Student Researcher (mentor: <a href="https://www.linkedin.com/in/hongsheng-yu-05788059/">Hongsheng Yu</a>)</p>
    <p class="experience-timeline__location">Mountain View / San Jose</p>
    <p class="experience-timeline__research"><em>Camera pose estimation given semantic floorplan -> ICRA 2026</em></p>
    
  </div>
</div>

<div class="experience-timeline__item" style="display: flex; align-items: center; margin-bottom: 20px; margin-top: 20px;">
  <img src="images/brown_logo.png" alt="logo" style="margin-right: 45px; margin-left: 20px; width: 135px;" />
  <div class="experience-timeline__content" style="text-align: left; line-height: 1.2;">
    <div class="experience-timeline__heading">
      <p class="experience-timeline__name">Brown University</p>
      <p class="experience-timeline__date">Sep. 2023 - Current</p>
    </div>
    <p>Ph.D. Research Assistant @ <a href="https://ivl.cs.brown.edu/" target="_blank">Interactive 3D Vision & Learning Lab</a></p>
    <p class="experience-timeline__research"><em>Controllable generation and 4D editing -> CVPR 2025, ECCV 2026</em></p>
    
  </div>
</div>

<div class="experience-timeline__item" style="display: flex; align-items: center; margin-bottom: 20px; margin-top: 20px;">
  <img src="images/multipleye_logo.png" alt="logo" style="margin-right: 45px; margin-left: 20px; width: 135px;" />
  <div class="experience-timeline__content" style="text-align: left; line-height: 1.2;">
    <div class="experience-timeline__heading">
      <p class="experience-timeline__name">MultiplEYE Co.</p>
      <p class="experience-timeline__date">Sep. 2022 - May 2023</p>
    </div>
    <p>Research Intern</p>
    <p class="experience-timeline__research"><em>Neural rendering in large real indoor scenes -> IROS 2024</em></p>
    
  </div>
</div>

<div class="experience-timeline__item" style="display: flex; align-items: center; margin-bottom: 40px; margin-top: 20px;">
  <img src="images/hyu_logo.png" alt="logo" style="margin-right: 75px; margin-left: 50px; width: 75px;" />
  <div class="experience-timeline__content" style="text-align: left; line-height: 1.2;">
    <div class="experience-timeline__heading">
      <p class="experience-timeline__name">Hanyang University</p>
      <p class="experience-timeline__date">Sep. 2021 - Aug. 2023</p>
    </div>
    <p>Master's Research Assistant @ <a href="https://rvlab.snu.ac.kr/" target="_blank"> Computer Vision Lab</a></p>
    <p class="experience-timeline__research"><em>Cross-domain generalization for optical flow estimation -> WACV 2023</em></p>
    
  </div>
</div>

</div>

<!-- - *2023.09 - current,* [Interactive 3D Vision & Learning Lab](https://ivl.cs.brown.edu/), Brown University
  - Ph.D. Research Assistant, 3D computer vision and generation -> CVPR 2025 and current projects
- *2022.09 - 2023.05,* [MultiplEYE Co.](https://multipleye.co/en/)
  - Research Intern, Neural rendering in large real indoor scenes -> IROS 2024
<!-- *2023.07*, Teaching Assistant, at [Samsung Electronics](https://www.samsung.com/us/about-us/our-business/) for one-day lab of AI Expert course -->
<!-- - *2021.09 - 2023.05,* [Computer vision Lab](https://rvlab.snu.ac.kr/), HYU
  - Master’s Research Assistant, Cross-domain generalization in optical flow -> WACV 2023 --> 

# Service <span style="font-family: Arial, sans-serif;">&amp;</span> Honors
- **Junior Organizer** for [1st 4DWorldModels Workshop](https://ivl.cs.brown.edu/4dworldmodels) at CVPR 2026
- <span class="recognition-chip">Outstanding reviewer</span> of [CVPR 2025](https://cvpr.thecvf.com/Conferences/2025/ProgramCommittee#all-outstanding-reviewer) (top <span style="color: #CC0000;">5.7%</span>) and [ECCV 2026](https://eccv.ecva.net/Conferences/2026/ProgramCommittee#outstanding-reviewer) (top <span style="color: #CC0000;">6.4%</span>)
- **Reviewer** for T-PAMI, SIGGRAPH, AAAI, WACV, CVPR, ECCV, RA-L
- **Scholarships**: [LG Electronics](https://www.lg.com/global/mobility) (2022), [BrainKorea21](https://bk21four.nrf.re.kr/index.jsp) (2021), [Scholarship for Excellent Achievement](https://www.uos.ac.kr/eng/web/main) (2019), [Seongnam Scholarship](https://snjh.or.kr/EH2017/) (2016)

# Educations
<!-- <details>
  <summary class="post-conent"> &nbsp; Click to Expand </summary>
  <article markdown="1" class="post-content"> -->
- <span class="education-row"><span>Ph.D. in CS, [Brown University](https://www.brown.edu/) (GPA: 4.0 / 4.0)</span><span class="education-date">Sep. 2023 - current</span></span>
- <span class="education-row"><span>M.S. in CS, [Hanyang University](https://www.hanyang.ac.kr/web/eng) (GPA: 4.0 / 4.0)</span><span class="education-date">Sep. 2021 - Aug. 2023</span></span>
- <span class="education-row"><span>B.S. in ECE, [University of Seoul](https://www.uos.ac.kr/en/main.do) (GPA: 4.3 / 4.5, <span class="recognition-chip">2nd place</span>)</span><span class="education-date">Mar. 2017 - Aug. 2021</span></span>
- <span style="color: #747980; font-size: 15px;">Mics: GRE 333/340, 4.0 (2021); TOEFL 103/120 (2022); TOEIC 990/990 (2020), 980/990 (2018)</span>
  <!-- </article>
<!-- </details> --> 

<!-- # 💬 Invited Talks
- *2021.08*, Lorem ipsum dolor sit amet, consectetur adipiscing elit. Vivamus ornare aliquet ipsum, ac tempus justo dapibus sit amet. 
- *2021.03*, Lorem ipsum dolor sit amet, consectetur adipiscing elit. Vivamus ornare aliquet ipsum, ac tempus justo dapibus sit amet.  \| [\[video\]](https://github.com/) -->

<footer class="site-update-band">Last updated: Nov 28, 2026</footer>
