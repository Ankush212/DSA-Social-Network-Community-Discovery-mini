"""Generate four-slide PowerPoint presentation."""
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN

prs = Presentation()

def add_title_slide(title, subtitle):
    slide = prs.slides.add_slide(prs.slide_layouts[0])
    slide.shapes.title.text = title
    slide.placeholders[1].text = subtitle
    return slide

def add_bullet_slide(title, bullets, image=None):
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    slide.shapes.title.text = title
    tf = slide.placeholders[1].text_frame
    for b in bullets:
        p = tf.add_paragraph()
        p.text = b
    if image and __import__("os").path.exists(image):
        slide.shapes.add_picture(image, Inches(6.5), Inches(1.5), width=Inches(3))
    return slide

add_title_slide("Case Study 07: Social Network Community Discovery",
                "BFS/DFS vs Disjoint Set Union (DSU)")

add_bullet_slide("Problem and Objective", [
    "Identify connected user communities from friendship graph.",
    "Vertex = user, Edge = friendship.",
    "Connected components define communities.",
    "Isolated users are individual communities.",
    "Compare BFS/DFS baseline with DSU incremental solution.",
])

add_bullet_slide("Algorithm and Implementation", [
    "BFS/DFS: adjacency list, O(V+E) per traversal.",
    "DSU: parent array + size array.",
    "Path compression + union by size.",
    "Find ~ O(alpha(V)) amortized.",
    "DSU supports incremental friendship additions.",
], image="results/graph.png")

add_bullet_slide("Experimental Results", [
    "Benchmarks on sparse/medium/disconnected/two-large-groups graphs.",
    "Runtime measured with time.perf_counter().",
    "DSU efficient for incremental updates.",
    "BFS/DFS suitable for static component discovery.",
], image="results/benchmark_summary.csv" if False else None)

add_bullet_slide("Conclusion and Recommendation", [
    "DSU recommended for incremental friendship additions.",
    "BFS/DFS recommended for static graph analysis.",
    "Limitations: DSU does not store edges; BFS/DFS recomputes.",
    "Future: weighted graphs, dynamic deletions.",
])

prs.save("presentation/Case_Study_07_Presentation.pptx")
print("Saved presentation.")
