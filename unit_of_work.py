class UnitOfWork:

    def __init__(self, session):
        self.session = session
    
    def execute_action(self, action):
        try:
            result = action()
            self.session.commit()
            return result
        except:
            self.session.rollback()
            raise
        finally:
            self.session.close()