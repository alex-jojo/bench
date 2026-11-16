"""English renderings of the mixed-language phrases in frozen Workflow skills."""


def skill_text(text):
    return (text.replace("Do not repeat已完成的 processing", "Do not repeat completed processing")
                .replace("outputs are present or可生成", "outputs are present or can be produced")
                .replace("standardized finalization流程", "standardized finalization procedures"))
