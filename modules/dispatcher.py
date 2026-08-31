import sys

def run(handler_func, *args, **kwargs):
    """
    Wrapper otomatis. Apapun fungsi yang dipanggil lewat 'run', 
    otomasis dieksekusi dan mengembalikan nilai True.
    """
    try:
        handler_func(*args, **kwargs)
    except Exception as e:
        print(f"[Dispatcher Error]: {e}")
    return True