def main():
    n  = input('Enter your message:')
    message_changed = convert(n)
    print(message_changed)
def convert(n):
      return n.replace(':)','🙂').replace(':(','🙁')
main()


     