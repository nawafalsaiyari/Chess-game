package chessGameProject;

public abstract class Piece {
	protected Color color;
	protected int value;
	protected boolean first;
	public Piece(Color c) {
		this.color=c;
	}
	public abstract boolean legalMove(Piece[][] board, Position from,Position to);
	public abstract String toString();
	public void moved() {
		first=false;
	}
	public boolean isStraightLine(Position from, Position to) {
		return (from.getColumn()==to.getColumn()||from.getRow()==to.getRow());
	}
	public boolean isDiagonalPath(Position from, Position to) {
		return(Math.abs(from.getRow()-to.getRow())==Math.abs(from.getColumn()-to.getColumn()));//difference must be the same for path to be diagonal
	}
	public  boolean isNotBlockedInAStraightLine(Piece[][] board, Position from,Position to) {
		if(! this.isStraightLine(from,to))//avoiding unwanted entries
			return false;
		if(from.getColumn()==to.getColumn()){
			// check the rows
			if(from.getRow()-to.getRow()>0) {
				//going from down to up the 2d array
				for(int i=from.getRow()-1;i>to.getRow();i--) {
					if(board[i][from.getColumn()]!=null)
						return false;
				}
				return true;
			}
			else {
				//going from up to down 
				for(int i = (from.getRow()+1);i<to.getRow();i++) { 
					if(board[i][from.getColumn()]!=null)
						return false;
				}
				return true;
			}
		}
		else{
			//rows are the same -> checking columns
			if(from.getColumn()-to.getColumn()<0) {
				//moving right 
				for(int i=from.getColumn()+1;i<to.getColumn();i++) {
					if(board[from.getRow()][i]!=null)
						return false;
				}	
				return true;
			}
			else {
				//moving left 
				for(int i= from.getColumn()-1;i>to.getColumn();i--) {
					if(board[from.getRow()][i] != null)
						return false;
				}
				return true;
			}
		}
	}
	public boolean isNotBlockedDiagonaly(Piece[][] board, Position from, Position to) {
		int colDiff= to.getColumn()-from.getColumn();//difference in columns
		int rowDiff = to.getRow()-from.getRow();//difference in rows
		if(rowDiff<0&&colDiff>0) {//going up to the right
			for(int i=from.getColumn()+1,j=from.getRow()-1;i<to.getColumn();i++,j--){
				if(board[j][i]!= null)
					return false;
			}
			return true;
		}
		else if(rowDiff<0&&colDiff<0){//up left
			for(int i= from.getColumn()-1,j= from.getRow()-1;i>to.getColumn();i--,j--) {
				if(board[j][i] != null)
					return false;
			}
			return true;
		}
		else if(rowDiff>0 && colDiff>0) {//down right
			for(int i=from.getColumn()+1,j=from.getRow()+1;i<to.getColumn();i++,j++) {
				if(board[j][i] != null)
					return false;
			}
			return true;
		}
		else if(rowDiff>0 && colDiff<0) {//down left
			for(int i=from.getColumn()-1,j=from.getRow()+1;i>to.getColumn();i--,j++) {
				if(board[j][i] != null)
					return false;
			}
			return true;
		}
		return false;
	}
	public boolean canLandOn(Piece[][] board,Position from ,Position to) {
		return (board[to.getRow()][to.getColumn()] ==null || canEat(board,from,to));
	}
	public boolean canEat(Piece[][] board,Position from ,Position to) {
		return(board[to.getRow()][to.getColumn()] !=null
				&& board[to.getRow()][to.getColumn()].color != this.color);
	}
	public Color getColor(){
		return color;
	}
}
