from core.orchestrator import SDLCOrchestrator

def main():
    orchestrator = SDLCOrchestrator()
    task = "构建一个具有用户注册和登录功能的 FastAPI 后端模块"
    result = orchestrator.run_workflow(task)
    print(result)

if __name__ == "__main__":
    main()