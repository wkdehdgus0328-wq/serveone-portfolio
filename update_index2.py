import sys
import re

file_path = r'c:\Users\cob\Desktop\취업자료26\지원서\서브원 지원서\index.html'

with open(file_path, 'r', encoding='utf-8') as f:
    text = f.read()

# Frontline 1
# new_5_1:
new_5_1 = """<div class="mb-16">
            <span class="text-[#E31837] font-inter font-bold text-[9px] tracking-[0.3em] block mb-3 uppercase">03. Procurement Process & CX</span>
            <h2 class="text-3xl md:text-5xl font-extrabold text-black tracking-tighter">
                인바운드 VOC 데이터 자산화 및 O2O 프로세스 개선 루프
            </h2>
            <p class="text-gray-600 mt-6 max-w-2xl text-sm leading-relaxed font-light break-keep">
                현장 최전선의 목소리를 디지털 데이터로 자산화하고, 물리적·인지적 병목을 해결하여 다수 이해관계자가 맞물린 O2O 인프라 운영 리드타임을 단축합니다.
            </p>
        </div>"""

# Find the exact text in current index and replace
# It starts with `<div class="mb-16">` and has `03. Customer Journey`
frontline_pattern = r'<div class="mb-16">\s*<span class="text-\[#00B36B\] font-inter font-bold text-\[9px\].*?</div>'
text, count = re.subn(frontline_pattern, new_5_1, text, flags=re.DOTALL, count=1)
if count:
    print("Replaced frontline 1")
else:
    print("Failed to replace frontline 1")

# Archive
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

# Replace the archive grids
archive_pattern = r'<div class="grid grid-cols-1 md:grid-cols-2 gap-8 max-w-5xl mx-auto">\s*<div class="cyber-card.*?</div>\s*</div>\s*</div>'
# wait, there are two `cyber-card`s in the grid.
# The `</div>` count needs to be matched.
text, count2 = re.subn(archive_pattern, new_7, text, flags=re.DOTALL)
if count2:
    print("Replaced archive block")
else:
    print("Archive block replace failed, let's use exact string search again")
    # let's try a different regex, finding the start of the grid until the closing div of the grid wrapper section
    # Since there's a unique h3 text in the grid:
    # "전사 배포 스케줄러 자동화 구축"
    import re
    # We find the start: `<div class="grid grid-cols-1 md:grid-cols-2 gap-8 max-w-5xl mx-auto">`
    # and we look for `전사 배포 스케줄러 자동화 구축` and then find the `</div>\s*</div>\s*</div>` after it
    # No, it's simpler:
    pattern2 = r'(<div class="grid grid-cols-1 md:grid-cols-2 gap-8 max-w-5xl mx-auto">.*?)<section class="py-32'
    # we can't replace the section class
    
with open(file_path, 'w', encoding='utf-8') as f:
    f.write(text)
