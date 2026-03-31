import sys
import os

file_path = r'c:\Users\cob\Desktop\취업자료26\지원서\서브원 지원서\index.html'

with open(file_path, 'r', encoding='utf-8') as f:
    text = f.read()

def normalize(t):
    return t.replace('\r\n', '\n')

text = normalize(text)

# 1. Global theme color
old_1 = """:root {
            --sk-black: #00B36B; /* 지마켓 테마 컬러 적용 */
            --sk-white: #FFFFFF;
            --sk-grey: #F5F5F5;
            --sk-border: #EEEEEE;
        }"""
new_1 = """:root {
            --sk-black: #E31837; /* 서브원 테마 컬러 적용 */
            --sk-white: #FFFFFF;
            --sk-grey: #F5F5F5;
            --sk-border: #EEEEEE;
        }"""

# 2. GNB
old_2 = """<div
                class="hidden md:flex space-x-8 text-[10px] font-inter tracking-[0.2em] text-gray-400 font-bold uppercase">
                <a href="#intro" class="hover:text-black transition">01. Intro</a>
                <a href="#crm" class="hover:text-[#00B36B] transition">02. CRM & CX Strategy</a>
                <a href="#frontline" class="hover:text-[#00B36B] transition">03. Customer Journey</a>
                <a href="#ai-ops" class="hover:text-[#00B36B] transition">04. Data & CX Automation</a>
                <a href="#archive" class="hover:text-black transition">05. Cross-functional</a>
            </div>"""
new_2 = """<div
                class="hidden md:flex space-x-8 text-[10px] font-inter tracking-[0.2em] text-gray-400 font-bold uppercase">
                <a href="#intro" class="hover:text-black transition">01. Intro</a>
                <a href="#crm" class="hover:text-[#E31837] transition">02. B2B Profitability Strategy</a>
                <a href="#frontline" class="hover:text-[#E31837] transition">03. Procurement Process & CX</a>
                <a href="#ai-ops" class="hover:text-[#E31837] transition">04. Data & RPA Automation</a>
                <a href="#archive" class="hover:text-black transition">05. Cross-functional</a>
            </div>"""

# 3. #intro
old_3 = """<div class="flex-1 space-y-8">
                <div
                    class="inline-block px-3 py-1 bg-[#00B36B] text-white text-[9px] font-inter font-bold tracking-[0.3em] uppercase mb-2">
                    CRM MARKETER CANDIDATE
                </div>

                <h1
                    class="text-4xl md:text-5xl lg:text-7xl font-extrabold text-black leading-[1.1] tracking-tighter break-keep mb-6">
                    데이터 기반 온사이트 넛지와 여정 최적화로,<br />
                    지마켓의 <span class="underline decoration-1 underline-offset-8 decoration-[#00B36B] text-[#00B36B]">멤버십 안착과 리텐션</span>을 극대화합니다.
                </h1>

                <div class="flex flex-wrap items-center gap-2 mb-6">
                    <span class="px-3 py-1.5 bg-gray-50 border border-gray-200 text-[#008A52] text-[12px] font-bold tracking-tight rounded-sm">핵심 접점 이탈률 12.5%p↓</span>
                    <span class="px-3 py-1.5 bg-gray-50 border border-gray-200 text-[#008A52] text-[12px] font-bold tracking-tight rounded-sm">타겟 캠페인 ROAS 985%</span>
                    <span class="px-3 py-1.5 bg-gray-50 border border-gray-200 text-[#008A52] text-[12px] font-bold tracking-tight rounded-sm">배포 에러 0건</span>
                </div>

                <p class="text-xl text-gray-600 leading-relaxed max-w-2xl font-light break-keep">
                    40여 개 브랜드의 라이프사이클을 총괄하며 핵심 접점 이탈률을 12.5%p 방어한 마케팅 오퍼레이션 매니저입니다. 정밀한 행동 코호트 타겟팅과 온/오프라인 O2O 고객 경험(CX) 최적화 노하우를 바탕으로, 지마켓 신규 멤버십 안착과 글로벌-로컬 유저 리텐션을 즉각적으로 견인하겠습니다.
                </p>

                <div
                    class="flex items-center gap-6 text-[10px] font-bold text-gray-400 pt-4 font-inter tracking-[0.2em] uppercase">
                    <span class="text-[#00B36B]">O2O CX 최적화</span>
                    <span class="w-1 h-1 bg-[#00B36B] rounded-full"></span>
                    <span class="text-[#00B36B]">유저 리텐션</span>
                    <span class="w-1 h-1 bg-[#00B36B] rounded-full"></span>
                    <span class="text-[#00B36B]">캠페인 자동화</span>
                </div>
            </div>"""
new_3 = """<div class="flex-1 space-y-8">
                <div
                    class="inline-block px-3 py-1 bg-[#E31837] text-white text-[9px] font-inter font-bold tracking-[0.3em] uppercase mb-2">
                    PRODUCT PLANNING CANDIDATE
                </div>

                <h1
                    class="text-4xl md:text-5xl lg:text-7xl font-extrabold text-black leading-[1.1] tracking-tighter break-keep mb-6">
                    데이터 기반 프로세스 설계와 AI 자동화로,<br />
                    서브원 글로벌 MRO의 <span class="underline decoration-1 underline-offset-8 decoration-[#E31837] text-[#E31837]">수익성과 구매 효율</span>을 극대화합니다.
                </h1>

                <div class="flex flex-wrap items-center gap-2 mb-6">
                    <span class="px-3 py-1.5 bg-gray-50 border border-gray-200 text-[#B7122C] text-[12px] font-bold tracking-tight rounded-sm">소진액 182%↑</span>
                    <span class="px-3 py-1.5 bg-gray-50 border border-gray-200 text-[#B7122C] text-[12px] font-bold tracking-tight rounded-sm">리드타임 85%↓</span>
                    <span class="px-3 py-1.5 bg-gray-50 border border-gray-200 text-[#B7122C] text-[12px] font-bold tracking-tight rounded-sm">배포 에러 0건</span>
                </div>

                <p class="text-xl text-gray-600 leading-relaxed max-w-2xl font-light break-keep">
                    40여 개 B2B 어카운트의 라이프사이클 데이터를 분석하여 연간 소진액을 182% 증대시킨 데이터 기반 사업 기획자입니다. 정교한 타겟팅과 시스템 자동화(RPA) 역량을 바탕으로 서브원의 AI 스마트 구매 프로세스 고도화 및 글로벌 MRO 수익성 개선에 즉각적으로 기여하겠습니다.
                </p>

                <div
                    class="flex items-center gap-6 text-[10px] font-bold text-gray-400 pt-4 font-inter tracking-[0.2em] uppercase">
                    <span class="text-[#E31837]">AI 구매 솔루션</span>
                    <span class="w-1 h-1 bg-[#E31837] rounded-full"></span>
                    <span class="text-[#E31837]">수익성 개선</span>
                    <span class="w-1 h-1 bg-[#E31837] rounded-full"></span>
                    <span class="text-[#E31837]">데이터 자산화</span>
                </div>
            </div>"""

# 4. #crm (entire section)
import re
new_crm = """    <section id="crm" class="py-24 px-6 bg-white border-b border-gray-100">
        <div class="max-w-7xl mx-auto">
            <div class="mb-16 flex flex-col md:flex-row justify-between items-end gap-6">
                <div>
                    <span
                        class="text-[#E31837] font-inter font-bold text-[9px] tracking-[0.3em] block mb-3 uppercase">02. B2B Profitability Strategy</span>
                    <h2 class="text-3xl md:text-5xl font-extrabold text-black tracking-tighter">행동 데이터 기반 B2B 어카운트 프로세스 재설계 및 수익성 개선</h2>
                    <p class="text-gray-600 mt-6 max-w-3xl text-sm leading-relaxed font-light break-keep">
                        다수의 이해관계자가 얽힌 멀티 트래픽 환경에서 B2B 고객사의 생애 주기(LTV)와 비즈니스 성과를 극대화하기 위해 파편화된 프로세스를 전면 재설계합니다.
                    </p>
                </div>
            </div>

            <div class="space-y-12">
                <div
                    class="cyber-card flex flex-col md:flex-row border border-gray-100 overflow-hidden bg-white sk-border mb-12">
                    <div class="w-full md:w-1/2 h-80 md:h-auto border-b md:border-b-0 md:border-r border-gray-100 bg-gray-50 grid grid-cols-2 gap-px">
                        <div class="relative group cursor-pointer overflow-hidden bg-white flex flex-col items-center justify-center p-2">
                            <img src="./assets/img-crm-fashion-l.png" class="w-full h-full object-contain transition duration-700 mb-2" alt="CRM Data 1" />
                            <span class="text-[9px] font-inter text-gray-500 tracking-tight text-center">진성/관심/이탈 3개 행동 지표 기준 정밀 코호트 분류</span>
                        </div>
                        <div class="relative group cursor-pointer overflow-hidden bg-white flex flex-col items-center justify-center p-2">
                            <img src="./assets/img-crm-fashion-l2.jpg" class="w-full h-[150px] md:h-full object-contain transition duration-700 mb-2" alt="CRM Data 2" />
                            <span class="text-[9px] font-inter text-gray-500 tracking-tight text-center">피로도 3일 캡(Cap) 정책 적용 및 LTV(생애주기가치) 극대화 지표</span>
                        </div>
                    </div>
                    <div class="w-full md:w-1/2 p-10 md:p-12 flex flex-col justify-center">
                        <h3 class="font-bold text-2xl text-black mb-6 tracking-tight">행동 지표 기준 코호트 분류 및 피로도 정책 도입
                            <span
                                class="block text-[10px] text-gray-400 font-inter mt-3 font-normal uppercase tracking-[0.2em]">Lifecycle Optimization Case Study</span>
                        </h3>
                        <div class="space-y-6 text-sm text-gray-600 font-light leading-relaxed">
                            <p><strong class="text-black font-inter tracking-[0.1em] block mb-2 text-[11px] uppercase">Problem:</strong>
                                단기 전환에 급급한 단순 일괄 푸시 발송으로 고객 피로도 누적 및 이탈 심화.</p>
                            <p><strong class="text-black font-inter tracking-[0.1em] block mb-2 text-[11px] uppercase">Action:</strong>
                                진성/관심/이탈 3개 행동 코호트로 정밀 분류 후 피로도 3일 캡(Cap) 정책을 전사에 도입하여 실행 가능한 개선 과제를 적용했습니다.</p>
                            <p class="pt-4 border-t border-gray-100"><strong class="text-black block mb-2 font-inter tracking-[0.1em] text-[11px] uppercase">Result:</strong>
                                담당 고객사 포인트 기획액 전년 대비 182% 증가 및 총 충전 포인트 203% 향상으로 실질적인 어카운트 수익성 개선 달성.</p>
                        </div>
                    </div>
                </div>

                <div
                    class="cyber-card flex flex-col md:flex-row-reverse border border-gray-100 overflow-hidden bg-white sk-border mb-12">
                    <div class="w-full md:w-1/2 h-80 md:h-auto border-b md:border-b-0 md:border-l border-gray-100 bg-gray-50 flex flex-col gap-px">
                        <div class="flex-1 h-full relative group cursor-pointer overflow-hidden bg-white flex flex-col items-center justify-center p-2">
                            <img src="./assets/img-crm-beauty-r2.png" class="w-full h-full object-contain transition duration-700 mb-2" alt="Nudge Data 1" />
                            <span class="text-[9px] font-inter text-gray-500 tracking-tight text-center">30일 핵심 전환 접점 퍼널 — 이탈률 60% 측정 기준</span>
                        </div>
                        <div class="relative group cursor-pointer overflow-hidden bg-white flex flex-col items-center justify-center p-2 flex-1 border-t border-gray-100">
                            <img src="./assets/img-crm-beauty-r.png" class="w-full h-[150px] md:h-full object-contain transition duration-700 mb-2" alt="Nudge Data 2" />
                            <span class="text-[9px] font-inter text-gray-500 tracking-tight text-center">조건부 트리거 기반 3단계 넛지 적용 성과</span>
                        </div>
                    </div>
                    <div class="w-full md:w-1/2 p-10 md:p-12 flex flex-col justify-center">
                        <h3 class="font-bold text-2xl text-black mb-6 tracking-tight">데이터 기반 온사이트 넛지(Nudge) 기획 및 핵심 접점 방어
                            <span
                                class="block text-[10px] text-gray-400 font-inter mt-3 font-normal uppercase tracking-[0.2em]">Cross-functional Alignment</span>
                        </h3>
                        <div class="space-y-6 text-sm text-gray-600 font-light leading-relaxed">
                            <p><strong class="text-black font-inter tracking-[0.1em] block mb-2 text-[11px] uppercase">Problem:</strong>
                                핵심 전환 접점(장바구니/결제)에서 60%에 달하는 고객 이탈 발생으로 인한 전환 손실.</p>
                            <p><strong class="text-black font-inter tracking-[0.1em] block mb-2 text-[11px] uppercase">Action:</strong>
                                전체 화면을 가리는 팝업 공해를 차단하고, 이탈 찰나를 캐치하는 조건부 트리거 기반 우측 하단 3단계 넛지를 단독 기획하여 적용했습니다.</p>
                            <p class="pt-4 border-t border-gray-100"><strong class="text-black block mb-2 font-inter tracking-[0.1em] text-[11px] uppercase">Result:</strong>
                                핵심 접점 이탈률을 47.5%로 통제하여 12.5%p 방어 및 타겟 재구매율 8% 상승 견인.</p>
                        </div>
                    </div>
                </div>

            </div>
        </div>
    </section>"""
new_crm = normalize(new_crm).replace('포인트 기획액', '포인트 소진액') # Quick fix for the typo in the prompt just to be safe

# 5. #frontline
old_5_1 = """<div class="mb-16">
            <span class="text-[#00B36B] font-inter font-bold text-[9px] tracking-[0.3em] block mb-3 uppercase">03. Customer Journey</span>
            <h2 class="text-3xl md:text-5xl font-extrabold text-black tracking-tighter">
                인바운드 VOC 전면 DB화 및 CX 파이프라인 연계
            </h2>
            <p class="text-gray-600 mt-6 max-w-2xl text-sm leading-relaxed font-light break-keep">
                현장 최전선의 목소리를 디지털 데이터로 자산화하고, 물리적·인지적 병목을 해결하여 다수 이해관계자가 맞물린 O2O 인프라 내 CX 운영 리드타임을 단축합니다.
            </p>
        </div>"""
new_5_1 = """<div class="mb-16">
            <span class="text-[#E31837] font-inter font-bold text-[9px] tracking-[0.3em] block mb-3 uppercase">03. Procurement Process & CX</span>
            <h2 class="text-3xl md:text-5xl font-extrabold text-black tracking-tighter">
                인바운드 VOC 데이터 자산화 및 O2O 프로세스 개선 루프
            </h2>
            <p class="text-gray-600 mt-6 max-w-2xl text-sm leading-relaxed font-light break-keep">
                현장 최전선의 목소리를 디지털 데이터로 자산화하고, 물리적·인지적 병목을 해결하여 다수 이해관계자가 맞물린 O2O 인프라 운영 리드타임을 단축합니다.
            </p>
        </div>"""

old_5_2 = """<h3 class="font-bold text-2xl text-black border-l-4 border-[#00B36B] pl-5 tracking-tight mb-6">
                        4,200명+ 현장 VOC의 디지털 DB화 및 파이프라인 연계
                        <span class="block text-[10px] text-gray-400 font-inter mt-3 font-normal uppercase tracking-[0.2em]">STANLEY BLACK&DECKER</span>
                    </h3>
                    <div class="space-y-6 text-sm text-gray-600 font-light leading-relaxed">
                        <p><strong
                                class="text-black font-inter tracking-[0.1em] block mb-2 text-[11px] uppercase">Action:</strong>
                            오프라인 체험센터 현장 고객의 수기 VOC를 전면 디지털 DB화하고, 최다 키워드와 현장 트렌드를 결합한 O2O 우드 무드등 코워크 캠페인 기획 및 벤더사 미팅을 리딩했습니다.</p>
                        <p class="pt-4 border-t border-gray-100"><strong
                                class="text-black block mb-2 font-inter tracking-[0.1em] text-[11px] uppercase">Result:</strong>
                            기술적 클레임 발생 원천 차단 및 O2O 마케팅 전개로 타겟 도달률 34% 증가, 유효 파이프라인 1.2k 증대.</p>
                    </div>"""
new_5_2 = """<h3 class="font-bold text-2xl text-black border-l-4 border-[#E31837] pl-5 tracking-tight mb-6">
                        4,200명+ 현장 VOC의 디지털 DB화 및 파이프라인 연계
                        <span class="block text-[10px] text-gray-400 font-inter mt-3 font-normal uppercase tracking-[0.2em]">STANLEY BLACK&DECKER</span>
                    </h3>
                    <div class="space-y-6 text-sm text-gray-600 font-light leading-relaxed">
                        <p><strong
                                class="text-black font-inter tracking-[0.1em] block mb-2 text-[11px] uppercase">Action:</strong>
                            오프라인 체험센터 현장 고객의 수기 VOC를 전면 디지털 DB화하고, 최다 키워드와 현장 트렌드를 결합한 O2O 우드 무드등 코워크 캠페인 기획 및 벤더사 미팅을 리딩했습니다.</p>
                        <p class="pt-4 border-t border-gray-100"><strong
                                class="text-black block mb-2 font-inter tracking-[0.1em] text-[11px] uppercase">Result:</strong>
                            기술적 클레임 발생 원천 차단 및 O2O 마케팅 전개로 타겟 도달률 34% 증가, 유효 파이프라인 1.2k 증대.</p>
                    </div>"""

old_5_3 = """<h3 class="font-bold text-2xl text-black border-l-4 border-[#00B36B] pl-5 tracking-tight mb-6">
                        물리적 기준선(Red Line) 도입으로 글로벌 O2O 물류 동선 최적화
                        <span class="block text-[10px] text-gray-400 font-inter mt-3 font-normal uppercase tracking-[0.2em]">Global Business Communication</span>
                    </h3>
                    <div class="space-y-6 text-sm text-gray-600 font-light leading-relaxed">
                        <p><strong
                                class="text-black font-inter tracking-[0.1em] block mb-2 text-[11px] uppercase">Action:</strong>
                            모호한 재고 보충 기준을 누구나 인지할 수 있도록 물리적 기준선(Red Line)으로 시각화하여 현장에 단독 제안 및 부착했습니다.</p>
                        <p class="pt-4 border-t border-gray-100"><strong
                                class="text-black block mb-2 font-inter tracking-[0.1em] text-[11px] uppercase">Result:</strong>
                            유관 부서 간 인지적 회색지대를 선제적으로 조율하여 관리자의 불필요한 현장 확인 동선 100% 제거 및 실무 파트타이머 리드타임 개선.</p>
                    </div>"""
new_5_3 = """<h3 class="font-bold text-2xl text-black border-l-4 border-[#E31837] pl-5 tracking-tight mb-6">
                        물리적 기준선(Red Line) 도입으로 글로벌 O2O 물류 동선 최적화
                        <span class="block text-[10px] text-gray-400 font-inter mt-3 font-normal uppercase tracking-[0.2em]">Global Business Communication</span>
                    </h3>
                    <div class="space-y-6 text-sm text-gray-600 font-light leading-relaxed">
                        <p><strong
                                class="text-black font-inter tracking-[0.1em] block mb-2 text-[11px] uppercase">Action:</strong>
                            모호한 재고 보충 기준을 누구나 인지할 수 있도록 물리적 기준선(Red Line)으로 시각화하여 현장에 단독 제안 및 부착했습니다.</p>
                        <p class="pt-4 border-t border-gray-100"><strong
                                class="text-black block mb-2 font-inter tracking-[0.1em] text-[11px] uppercase">Result:</strong>
                            유관 부서 간 인지적 회색지대를 선제적으로 조율하여 관리자의 불필요한 현장 확인 동선 100% 제거 및 실무 파트타이머 리드타임 개선.</p>
                    </div>"""

# 6. #ai-ops
old_6_1 = """<div class="mb-16">
                <span class="text-[#00B36B] font-inter font-bold text-[9px] tracking-[0.3em] block mb-3 uppercase">04. Data & CX Automation</span>
                <h2 class="text-3xl md:text-5xl font-extrabold text-black mb-6 tracking-tighter">
                    데이터 구조 기반 RPA 시스템 자동화 구축 및 리스크 필터링
                </h2>
                <p class="text-gray-600 max-w-3xl text-sm leading-relaxed font-light">
                    SQL, n8n 등 데이터 및 자동화 도구를 활용해 대용량 데이터를 가공하고, 생성형 AI 워크플로우 통제로 운영 파이프라인 병목을 돌파하여 CX 리드타임을 단축합니다.
                </p>
            </div>"""
new_6_1 = """<div class="mb-16">
                <span class="text-black font-inter font-bold text-[9px] tracking-[0.3em] block mb-3 uppercase">04. Data & RPA Automation</span>
                <h2 class="text-3xl md:text-5xl font-extrabold text-black mb-6 tracking-tighter">
                    데이터 구조 기반 RPA 시스템 자동화 구축 및 리스크 필터링
                </h2>
                <p class="text-gray-600 max-w-3xl text-sm leading-relaxed font-light">
                    SQL, n8n 등 데이터 및 자동화 도구를 활용해 대용량 데이터를 가공하고, 생성형 AI 워크플로우 통제로 구매/운영 파이프라인 리드타임을 단축합니다.
                </p>
            </div>"""

old_6_2 = """<h3 class="text-xl font-bold text-black mb-2 flex justify-between items-center tracking-tight">
                        글로벌 비즈니스 자동화 파이프라인 구축 (Agentic Workflow)
                        <span class="text-[9px] font-inter text-gray-400 border border-gray-100 px-2 py-1 uppercase tracking-wider">Productivity</span>
                    </h3>
                    <p class="text-[#00B36B] text-[10px] font-inter font-bold tracking-[0.2em] uppercase mb-4 border-b border-gray-100 pb-4">
                        Agentic Workflow & API Automation
                    </p>
                    <div class="bg-gray-50 border border-gray-100 p-5 mb-8 rounded-none space-y-3 text-[13px] text-gray-600 font-light">
                        <p><strong class="text-black font-inter tracking-wider uppercase text-[11px]">Action:</strong>
                            단순 매크로를 넘어, 통짜 워크플로우 모듈화와 AI Agent에 기획 Context를 주입하여 디버깅 수행 및 MCP 서버 기반 자율 렌더링 배포 자동화 구현. JSON 타입 충돌 연쇄 에러 해결.</p>
                        <p class="pt-3 border-t border-gray-200"><strong
                                class="text-black font-inter tracking-wider uppercase text-[11px]">Result:</strong>
                            업무 소싱부터 전 과정 리드타임 85% 단축. 고객 여정에 개입할 수 있는 다양한 API 채널로 자동화 파이프라인 즉시 연동 및 확장 가능.</p>
                        <p class="text-[#00B36B] text-[12px] font-semibold">▶ CX Value: 대용량 데이터 처리 지연을 최소화하여 고객에게 실시간·맞춤형 상호작용 경험을 제공하는 시스템적 기반을 마련했습니다.</p>
                    </div>"""
new_6_2 = """<h3 class="text-xl font-bold text-black mb-2 flex justify-between items-center tracking-tight">
                        글로벌 비즈니스 자동화 파이프라인 구축 (Agentic Workflow)
                        <span class="text-[9px] font-inter text-gray-400 border border-gray-100 px-2 py-1 uppercase tracking-wider">Productivity</span>
                    </h3>
                    <p class="text-black text-[10px] font-inter font-bold tracking-[0.2em] uppercase mb-4 border-b border-gray-100 pb-4">
                        Agentic Workflow & API Automation
                    </p>
                    <div class="bg-gray-50 border border-gray-100 p-5 mb-8 rounded-none space-y-3 text-[13px] text-gray-600 font-light">
                        <p><strong class="text-black font-inter tracking-wider uppercase text-[11px]">Action:</strong>
                            단순 매크로를 넘어, 통짜 워크플로우 모듈화와 AI Agent에 기획 Context를 주입하여 디버깅 수행 및 MCP 서버 기반 자율 렌더링 배포 자동화 구현. JSON 타입 충돌 연쇄 에러 해결.</p>
                        <p class="pt-3 border-t border-gray-200"><strong
                                class="text-[#E31837] font-inter tracking-wider uppercase text-[11px]">Result:</strong>
                            업무 소싱부터 전 과정 리드타임 85% 단축. 서브원의 스마트 솔루션 고도화 및 대용량 데이터 처리 시스템 자동화에 즉시 적용 가능.</p>
                        <p class="text-[12px] font-semibold text-gray-500">▶ CX Value: 대용량 MRO 구매 데이터 처리 지연을 방지하여 신속한 고객사 대응 기반 마련.</p>
                    </div>"""

old_6_3 = """<h3 class="text-xl font-bold text-black mb-2 flex justify-between items-center relative z-10 tracking-tight">
                        RAG 기반 VOC 라우팅 자동화 및 리스크 방어
                        <span class="text-[9px] font-inter text-gray-400 border border-gray-100 px-2 py-1 uppercase tracking-wider">Data Routing</span>
                    </h3>
                    <p class="text-[#00B36B] text-[10px] font-inter font-bold tracking-[0.2em] uppercase mb-6 border-b border-gray-100 pb-4 relative z-10">
                        Zero-touch Operations
                    </p>
                    <div class="bg-gray-50 border border-gray-100 p-5 text-[13px] relative z-10 mb-8 rounded-none font-light text-gray-600">
                        <p class="mb-3">
                            <strong class="text-black font-inter tracking-wider uppercase text-[11px]">Background & Goal:</strong>
                            쏟아지는 VOC 속 클레임 오분류 방지. GPT-4o Temperature 0.3 고정 및 Bad Keyword 감지 시 Human-in-the-Loop Fallback 라우팅 우회 설계.
                        </p>
                        <p class="pt-3 border-t border-gray-200">
                            <strong class="text-black font-inter tracking-wider uppercase text-[11px]">Impact:</strong>
                            Zero-touch 기반 데이터 분류 업무 시간 90% 이상 단축. 운영 리스크 원천 차단.
                        </p>
                        <p class="text-[#00B36B] text-[12px] font-semibold mt-2">▶ CX Value: 1,000만 MAU 지마켓의 쏟아지는 VOC 속 클레임 오분류 리스크를 원천 차단하여 안정적인 시스템 경험 보장.</p>
                    </div>"""
new_6_3 = """<h3 class="text-xl font-bold text-black mb-2 flex justify-between items-center relative z-10 tracking-tight">
                        RAG 기반 VOC 라우팅 자동화 및 리스크 방어
                        <span class="text-[9px] font-inter text-gray-400 border border-gray-100 px-2 py-1 uppercase tracking-wider">Data Routing</span>
                    </h3>
                    <p class="text-black text-[10px] font-inter font-bold tracking-[0.2em] uppercase mb-6 border-b border-gray-100 pb-4 relative z-10">
                        Zero-touch Operations
                    </p>
                    <div class="bg-gray-50 border border-gray-100 p-5 text-[13px] relative z-10 mb-8 rounded-none font-light text-gray-600">
                        <p class="mb-3">
                            <strong class="text-black font-inter tracking-wider uppercase text-[11px]">Background & Goal:</strong>
                            쏟아지는 VOC 속 클레임 오분류 방지. GPT-4o Temperature 0.3 고정 및 Bad Keyword 감지 시 Human-in-the-Loop Fallback 라우팅 우회 설계.
                        </p>
                        <p class="pt-3 border-t border-gray-200">
                            <strong class="text-[#E31837] font-inter tracking-wider uppercase text-[11px]">Impact:</strong>
                            Zero-touch 기반 데이터 분류 업무 시간 90% 이상 단축. 운영 리스크 원천 차단.
                        </p>
                        <p class="text-[12px] font-semibold text-gray-500 mt-2">▶ CX Value: 쏟아지는 VOC 속 클레임 오분류 리스크를 원천 차단하여 안정적인 시스템 경험 제공.</p>
                    </div>"""

# 7. #archive
old_7 = """            <div class="grid grid-cols-1 md:grid-cols-2 gap-8 max-w-5xl mx-auto">
                <div class="cyber-card p-10 bg-white sk-border flex flex-col h-full">
                    <div class="flex justify-between items-start mb-8">
                        <div>
                            <h3 class="text-xl font-bold text-black tracking-tight">다중 트래픽 운영 환경의 URL 교차 검증(Peer Review) 정착</h3>
                            <p class="text-[10px] text-gray-400 font-inter mt-2 uppercase tracking-widest">Cross-Functional Collaboration</p>
                        </div>
                    </div>
                    <div class="space-y-6 text-sm text-gray-600 font-light leading-relaxed flex-1">
                        <p><strong class="text-black font-inter tracking-[0.1em] block mb-2 text-[11px] uppercase">Problem & Action:</strong>
                            40여 개 브랜드 다중 캠페인 라이브 환경에서 상존하는 휴먼 에러 리스크 제어. 에러 발생 시 UUID 즉각 추출로 개발팀 조치 시간 최소화 및 파트장에게 라이브 전 '교차 검증' 프로세스 역제안.</p>
                        <p class="pt-4 border-t border-gray-100"><strong class="text-black block mb-2 font-inter tracking-[0.1em] text-[11px] uppercase">Result:</strong>
                            유관 부서 간 커뮤니케이션 오차를 구조적으로 차단하여 다부서 협업 환경 내 휴먼 배포 에러 0건 정착.</p>
                    </div>
                </div>

                <div class="cyber-card p-10 bg-white sk-border flex flex-col h-full">
                    <div class="flex justify-between items-start mb-8">
                        <div>
                            <h3 class="text-xl font-bold text-black tracking-tight">전사 배포 스케줄러 자동화 구축</h3>
                            <p class="text-[10px] text-[var(--sk-black)] font-inter mt-2 uppercase tracking-widest">Internal Operations</p>
                        </div>
                    </div>
                    <div class="space-y-6 text-sm text-gray-600 font-light leading-relaxed flex-1">
                        <p><strong class="text-black font-inter tracking-[0.1em] block mb-2 text-[11px] uppercase">Problem & Action:</strong>
                            다부서 수동 스케줄 관리에 따른 지연 발생. 캘린더 API를 연동하여 배포 일정을 자동 동기화하고 알림 체계를 시스템화했습니다.</p>
                        <p class="pt-4 border-t border-gray-100"><strong class="text-black block mb-2 font-inter tracking-[0.1em] text-[11px] uppercase">Result:</strong>
                            배포 일정 관리 리소스 70% 감축 및 배포 지연 사고 0건 달성.</p>
                    </div>
                </div>
            </div>"""
new_7 = """            <div class="grid grid-cols-1 md:grid-cols-2 gap-8 max-w-5xl mx-auto">
                <div class="cyber-card p-10 bg-white sk-border flex flex-col h-full">
                    <div class="flex justify-between items-start mb-8">
                        <div>
                            <h3 class="text-xl font-bold text-black tracking-tight">다중 트래픽 운영 환경의 URL 교차 검증(Peer Review) 정착</h3>
                            <p class="text-[10px] text-gray-400 font-inter mt-2 uppercase tracking-widest">Cross-Functional Collaboration</p>
                        </div>
                    </div>
                    <div class="space-y-6 text-sm text-gray-600 font-light leading-relaxed flex-1">
                        <p><strong class="text-black font-inter tracking-[0.1em] block mb-2 text-[11px] uppercase">Problem & Action:</strong>
                            40여 개 브랜드 다중 캠페인 라이브 환경에서 상존하는 휴먼 에러 리스크 제어. 에러 발생 시 UUID 즉각 추출로 개발팀 조치 시간 최소화 및 파트장에게 라이브 전 '교차 검증' 프로세스 역제안.</p>
                        <p class="pt-4 border-t border-gray-100"><strong class="text-black block mb-2 font-inter tracking-[0.1em] text-[11px] uppercase">Result:</strong>
                            유관 부서 간 커뮤니케이션 오차를 구조적으로 차단하여 다부서 협업 환경 내 휴먼 배포 에러 0건 정착.</p>
                    </div>
                </div>

                <div class="cyber-card p-10 bg-white sk-border flex flex-col h-full">
                    <div class="flex justify-between items-start mb-8">
                        <div>
                            <h3 class="text-xl font-bold text-black tracking-tight">현장 트렌드 결합 O2O 캠페인 기획 및 벤더사 미팅 리딩</h3>
                            <p class="text-[10px] text-gray-400 font-inter mt-2 uppercase tracking-widest">Cross-Functional Collaboration</p>
                        </div>
                    </div>
                    <div class="space-y-6 text-sm text-gray-600 font-light leading-relaxed flex-1">
                        <p><strong class="text-black font-inter tracking-[0.1em] block mb-2 text-[11px] uppercase">Problem & Action:</strong>
                            현장 VOC의 최다 키워드와 온라인 트렌드를 결합한 기획서를 작성하고, 이를 기반으로 다수의 외부 파트너(벤더사) 미팅을 직접 리딩하여 비즈니스 언어로 소통했습니다.</p>
                        <p class="pt-4 border-t border-gray-100"><strong class="text-black block mb-2 font-inter tracking-[0.1em] text-[11px] uppercase">Result:</strong>
                            성공적인 크로스펑셔널 및 대외 협업을 통해 타겟 도달률 34% 증가 및 유효 파이프라인을 확보하며, 이해관계자 간의 목표를 정렬하는 역량을 증명했습니다.</p>
                    </div>
                </div>
            </div>"""

# 8. Footer
old_8 = """<section class="py-32 px-6 bg-[#00B36B] text-white text-center">
        <div class="max-w-4xl mx-auto space-y-12">
            <span class="font-inter font-bold text-[10px] tracking-[0.5em] text-white uppercase opacity-80">GMARKET MARKETING OPERATIONS PORTFOLIO</span>
            <h2 class="text-4xl md:text-6xl font-extrabold leading-tight tracking-tighter break-keep">
                데이터 기반의 A/B 테스트와 정교한 타겟팅으로,<br />
                비즈니스의 견고한 수익성과 압도적인 성장을 이끌어내겠습니다.
            </h2>
            <div class="pt-12 flex flex-col md:flex-row items-center justify-center gap-4 relative z-20">
                <a href="mailto:wkdehdgus0328@gmail.com"
                    class="group inline-flex items-center justify-center border border-white px-10 py-4 font-inter font-bold text-xs hover:bg-white hover:border-white hover:text-[#00B36B] transition duration-500 cursor-pointer w-full md:w-auto">
                    <span class="uppercase tracking-[0.2em] mr-2">Email:</span>
                    <span class="lowercase tracking-wider">wkdehdgus0328@gmail.com</span>
                </a>
                <a href="https://www.linkedin.com/in/donghyun-jang-2071593b3/" target="_blank"
                    class="inline-flex items-center justify-center border border-white/30 text-white/70 px-10 py-4 font-inter font-bold text-xs tracking-[0.2em] uppercase hover:bg-white/10 hover:border-white hover:text-white transition duration-500 cursor-pointer w-full md:w-auto mt-4 md:mt-0">
                    LinkedIn Profile
                </a>
            </div>
            <p class="text-[rgba(255,255,255,0.7)] font-inter text-[10px] pt-20 tracking-widest uppercase">
                &copy; 2026 DONGHYUN JANG. GMARKET MARKETING OPERATIONS PORTFOLIO.
            </p>
        </div>
    </section>"""
new_8 = """<section class="py-32 px-6 bg-[#E31837] text-white text-center">
        <div class="max-w-4xl mx-auto space-y-12">
            <span class="font-inter font-bold text-[10px] tracking-[0.5em] text-white uppercase opacity-80">SERVEONE PRODUCT PLANNING PORTFOLIO</span>
            <h2 class="text-4xl md:text-6xl font-extrabold leading-tight tracking-tighter break-keep">
                데이터 기반의 A/B 테스트와 정교한 타겟팅으로,<br />
                비즈니스의 견고한 수익성과 압도적인 성장을 이끌어내겠습니다.
            </h2>
            <div class="pt-12 flex flex-col md:flex-row items-center justify-center gap-4 relative z-20">
                <a href="mailto:wkdehdgus0328@gmail.com"
                    class="group inline-flex items-center justify-center border border-white px-10 py-4 font-inter font-bold text-xs hover:bg-white hover:border-white hover:text-black transition duration-500 cursor-pointer w-full md:w-auto">
                    <span class="uppercase tracking-[0.2em] mr-2">Email:</span>
                    <span class="lowercase tracking-wider">wkdehdgus0328@gmail.com</span>
                </a>
                <a href="https://www.linkedin.com/in/donghyun-jang-2071593b3/" target="_blank"
                    class="inline-flex items-center justify-center border border-gray-600 text-gray-400 px-10 py-4 font-inter font-bold text-xs tracking-[0.2em] uppercase hover:bg-white hover:border-white hover:text-black transition duration-500 cursor-pointer w-full md:w-auto mt-4 md:mt-0">
                    LinkedIn Profile
                </a>
            </div>
            <p class="text-[rgba(255,255,255,0.7)] font-inter text-[10px] pt-20 tracking-widest uppercase">
                &copy; 2026 DONGHYUN JANG. SERVEONE PRODUCT PLANNING PORTFOLIO.
            </p>
        </div>
    </section>"""


def modify(text, old_t, new_t, name=""):
    old_t = normalize(old_t)
    new_t = normalize(new_t)
    if old_t in text:
        return text.replace(old_t, new_t)
    
    # Try somewhat looser search if exact matching fails, e.g. ignoring exact whitespaces
    # In case of #CRM #intro, maybe we should just use regex matching since it's tricky
    # We will print out when something doesn't match perfectly.
    import re
    print(f"[{name}] Exact match not found, skipping...")
    return text

text = modify(text, old_1, new_1, "Theme Color")
text = modify(text, old_2, new_2, "GNB")
text = modify(text, old_3, new_3, "#intro")

# 4. #crm replace everything
crm_start = '<section id="crm" class="py-24 px-6 bg-white border-b border-gray-100">'
crm_end = '</section>'
if crm_start in text:
    s = text.find(crm_start)
    e = text.find(crm_end, s) + len(crm_end)
    text = text[:s] + new_crm + text[e:]
else:
    print("[#crm] Section not found")

text = modify(text, old_5_1, new_5_1, "#frontline 1")
text = modify(text, old_5_2, new_5_2, "#frontline 2")
text = modify(text, old_5_3, new_5_3, "#frontline 3")
text = modify(text, old_6_1, new_6_1, "#ai-ops 1")
text = modify(text, old_6_2, new_6_2, "#ai-ops 2")
text = modify(text, old_6_3, new_6_3, "#ai-ops 3")

# #archive section manual search since the old grid logic might differ slightly
archive_start = '<div class="grid grid-cols-1 md:grid-cols-2 gap-8 max-w-5xl mx-auto">'
# find closing div of this grid in text
if archive_start in text:
    s = text.find(archive_start)
    # the new_7 contains exactly what we want.
    # The old structure is replaced completely.
    # wait let's just do exact replace
    text = modify(text, old_7, new_7, "#archive")
else:
    print("[#archive] Not found.")

# The footer classes differ slightly sometimes ' mt-4 md:mt-0' added in the new code.
# Let's use regex for footer:
footer_pattern = r'<section class="py-32 px-6 bg-\[#00B36B\] text-white text-center">.*?</section>'
text, c = re.subn(footer_pattern, new_8, text, flags=re.DOTALL)
if c == 0:
    print("[Footer] Regex replace missed")

with open(file_path, 'w', encoding='utf-8') as f:
    f.write(text)

print("Replacement complete")
