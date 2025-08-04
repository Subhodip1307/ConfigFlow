import yaml

class ExecutionClass:
    def send(self,other_data):
        raise NotImplementedError("")

class ValidationLogic:
    fields_logic:dict=dict()#fileds name and datatype
    
    def add_logic(self,field_name,datatype):
        self.fields_logic[field_name]=datatype
        return self


class Validator:
    logic=dict()

    def add_item(self,name,item):
        self.logic[name]=item

class IndexBase:
    index={}
    vali=Validator()
    def register(self,klass:ExecutionClass,name:str):
        self.index[name]=klass
        v=ValidationLogic()
        self.vali.add_item(name,v)
        return v

class Parser:
    def run(self,index:IndexBase,file_name):
        with open(file_name, "r") as file:
            config:dict = yaml.safe_load(file)
            self.check_keys(set(index.index.keys()),set(config.keys()))
            self.check_variables(config,index)
            self.converter_and_execute(config,index.index)

    def check_keys(self,keys:set,file_keys:set):
        if not (file_keys.issubset(set(keys))):
            raise ValueError(f"Unknown Functions {file_keys-keys}")

    def check_variables(self,data:dict[dict],index:IndexBase):
        for k,v in index.vali.logic.items():
            try:    
                for item,value in v.fields_logic.items():
                    if k in data and  not type(data[k][item])==value:
                        raise TypeError(f"Miss matched type, in class {k} field {item} should be {value}")
            except KeyError:
                raise KeyError(f"class {k} has no attribute called {item}")
                
    def converter_and_execute(self,data:dict,index:dict[ExecutionClass]):
        for k,v in data.items():
            index[k]().send(v)




if __name__ == "__main__":

    class Myclass(ExecutionClass):
        def send(self,other_data):
            print("I am runing ",other_data)
    class Truhaclass(ExecutionClass):
        def send(self,other_data):
            print("I am runing ",other_data)
    
    index=IndexBase()
    index.register(Myclass,"amrclass").add_logic("host",str).add_logic("port",int)
    index.register(Truhaclass,"trishaclass").add_logic("host",str).add_logic("port",int)
    p=Parser()
    p.run(index,"config.yml")